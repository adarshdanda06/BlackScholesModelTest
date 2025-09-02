import requests
import time
import threading
import random
import numpy as np
from scipy.stats import norm
from collections import deque
from decimal import Decimal, getcontext
ASSET_ID = "bitcoin"
VS_CURRENCY = "usd"
API_URL = f"https://api.coingecko.com/api/v3/simple/price?ids={ASSET_ID}&vs_currencies={VS_CURRENCY}"
RISK_FREE_RATE = 0.05
VOLATILITY = 0.70
TIME_TO_EXPIRATION = 1 / 365
BOT_TRADE_SIZE = 0.01
SIMULATION_SPEED = 1
getcontext().prec = 18


def black_scholes_call(S, K, T, r, sigma):
    if S <= 0 or K <= 0 or T <= 0 or sigma <= 0:
        return 0

    d1 = (np.log(S / K) + (r + 0.5 * sigma ** 2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)

    call_price = (S * norm.cdf(d1, 0.0, 1.0) - K * np.exp(-r * T) * norm.cdf(d2, 0.0, 1.0))
    return call_price

class OrderBook:
    def __init__(self):
        self.bids = []
        self.asks = []
        self.trade_history = deque(maxlen=20)
        self._lock = threading.Lock()
        self._order_id_counter = 0

    def add_order(self, side, price, size):
        with self._lock:
            self._order_id_counter += 1
            order_id = self._order_id_counter
            order = [Decimal(price), Decimal(size), order_id]

            if side == 'buy':
                self.bids.append(order)
                self.bids.sort(key=lambda x: x[0], reverse=True)
            elif side == 'sell':
                self.asks.append(order)
                self.asks.sort(key=lambda x: x[0])
            
            print(f"➕  New {'BUY' if side == 'buy' else 'SELL'} order added: {size:.4f} @ ${price:,.2f}")
            self.match_orders()

    def match_orders(self):
        while self.bids and self.asks and self.bids[0][0] >= self.asks[0][0]:
            highest_bid = self.bids[0]
            lowest_ask = self.asks[0]

            trade_price = lowest_ask[0] # Trades happen at the ask price
            trade_size = min(highest_bid[1], lowest_ask[1])

            print(f"🤝  TRADE EXECUTED: {trade_size:.6f} BTC at ${trade_price:,.2f}")
            self.trade_history.append({'price': trade_price, 'size': trade_size, 'time': time.time()})

            highest_bid[1] -= trade_size
            lowest_ask[1] -= trade_size

            if highest_bid[1].is_zero():
                self.bids.pop(0)
            if lowest_ask[1].is_zero():
                self.asks.pop(0)
    
    def get_market_mid_price(self):
        with self._lock:
            if self.bids and self.asks:
                return (self.bids[0][0] + self.asks[0][0]) / 2
            return None

    def display(self):
        with self._lock:
            print("\n" + "="*50)
            print(" " * 18 + "ORDER BOOK")
            print("="*50)
            
            print(f"{'ASKS (SELL)':^25} | {'BIDS (BUY)':^25}")
            print(f"{'Price (USD)':<12}{'Size (BTC)':>12} | {'Price (USD)':<12}{'Size (BTC)':>12}")
            print("-"*25 + "|" + "-"*25)

            # Display up to 10 asks and 10 bids
            for i in range(10):
                ask_str = ""
                if i < len(self.asks):
                    ask = self.asks[i]
                    ask_str = f"${ask[0]:<11,.2f}{float(ask[1]):>12.6f}"

                bid_str = ""
                if i < len(self.bids):
                    bid = self.bids[i]
                    bid_str = f"${bid[0]:<11,.2f}{float(bid[1]):>12.6f}"
                
                print(f"{ask_str:<25} | {bid_str:<25}")

            print("\n" + "="*20 + " RECENT TRADES " + "="*18)
            if not self.trade_history:
                print(" " * 15 + "No trades yet.")
            else:
                for trade in reversed(self.trade_history):
                    trade_time = time.strftime('%H:%M:%S', time.localtime(trade['time']))
                    print(f"  [{trade_time}]  {float(trade['size']):.6f} BTC at ${trade['price']:,.2f}")
            print("="*50 + "\n")

class TradingBot:
    def __init__(self, order_book):
        self.order_book = order_book
        self.running = False

    def fetch_price(self):

        try:
            response = requests.get(API_URL)
            response.raise_for_status()
            data = response.json()
            return data[ASSET_ID][VS_CURRENCY]
        except requests.exceptions.RequestException as e:
            print(f"Error fetching price: {e}")
            return None

    def get_signal(self):
        current_price = self.fetch_price()
        if current_price is None:
            return 'HOLD', None
        strike_price = current_price * 1.01

        call_value = black_scholes_call(current_price, strike_price, TIME_TO_EXPIRATION, RISK_FREE_RATE, VOLATILITY)
      
        option_premium_ratio = call_value / current_price
        if option_premium_ratio > 0.018: # If option is "expensive"
            signal = 'BUY'
        elif option_premium_ratio < 0.012: # If option is "cheap"
            signal = 'SELL'
        else:
            signal = 'HOLD'
            
        print(f"🧠  BOT ANALYZING: Price=${current_price:,.2f}, Call Value=${call_value:.2f}, Ratio={option_premium_ratio:.4f} -> Signal: {signal}")
        return signal, current_price

    def run(self):
        self.running = True
        while self.running:
            signal, price = self.get_signal()
            if price and signal != 'HOLD':
                if signal == 'BUY':
                    order_price = price * 0.9995
                    self.order_book.add_order('buy', order_price, BOT_TRADE_SIZE)
                elif signal == 'SELL':
                    order_price = price * 1.0005
                    self.order_book.add_order('sell', order_price, BOT_TRADE_SIZE)
            
            time.sleep(15 * SIMULATION_SPEED)
    
    def stop(self):
        self.running = False


def simulate_market_activity(order_book, stop_event):
    while not stop_event.is_set():
        mid_price = order_book.get_market_mid_price()
        if mid_price is None: # If book is empty, wait for bot
            time.sleep(2 * SIMULATION_SPEED)
            continue
            
        side = random.choice(['buy', 'sell'])
        # Place orders within 1% of the mid price
        price_offset = (random.random() - 0.5) * 0.02 * float(mid_price)
        order_price = float(mid_price) + price_offset
        order_size = random.uniform(0.001, 0.05)
        
        order_book.add_order(side, order_price, order_size)
        
        time.sleep(random.uniform(1, 5) * SIMULATION_SPEED)



if __name__ == "__main__":
    try:
        order_book = OrderBook()
        bot = TradingBot(order_book)
        stop_market_sim = threading.Event()

        bot_thread = threading.Thread(target=bot.run)
        bot_thread.daemon = True
        bot_thread.start()
        
        market_thread = threading.Thread(target=simulate_market_activity, args=(order_book, stop_market_sim))
        market_thread.daemon = True
        market_thread.start()

        while True:
            order_book.display()
            time.sleep(10 * SIMULATION_SPEED)

    except KeyboardInterrupt:
        print("\n🛑  Stopping")
        bot.stop()
        stop_market_sim.set()
        print("✅  Application closed.")
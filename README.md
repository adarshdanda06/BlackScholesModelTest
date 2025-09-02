# Black-Scholes Model Trading Bot

A Python-based trading simulation that uses the Black-Scholes option pricing model to make automated trading decisions for Bitcoin. This project demonstrates how mathematical finance models can be applied to cryptocurrency trading strategies.

## What This Project Does

This trading bot:
- **Fetches real-time Bitcoin prices** from the CoinGecko API
- **Calculates option values** using the Black-Scholes formula
- **Makes trading decisions** based on option premium ratios
- **Simulates a live order book** with bid/ask orders
- **Executes trades** when orders match
- **Provides real-time market visualization** of the order book and trade history

## Key Features

- **Real-time price feeds** from cryptocurrency APIs
- **Black-Scholes option pricing** calculations
- **Automated trading signals** based on mathematical models
- **Order book simulation** with bid/ask matching
- **Market activity simulation** for testing
- **Real-time order book display** with trade history
- **Threaded execution** for concurrent operations

## Prerequisites

- Python 3.8 or higher
- pip (Python package installer)
- Internet connection (for API calls)

## Installation Steps

### 1. Clone or Download the Project
```bash
# If using git
git clone <repository-url>
cd BlackScholesModelTest

# Or simply download and extract the files to a directory
```

### 2. Set Up Virtual Environment (Recommended)
```bash
# Create a virtual environment
python3 -m venv venv

# Activate the virtual environment
# On macOS/Linux:
source venv/bin/activate

# On Windows:
venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

## How to Run

### 1. Basic Execution
```bash
python blackscholes.py
```

### 2. With Virtual Environment
```bash
# Make sure virtual environment is activated
source venv/bin/activate  # macOS/Linux
# or
venv\Scripts\activate     # Windows

# Then run the script
python blackscholes.py
```

## What You'll See

When you run the application, you'll see:

1. **Real-time order book display** showing:
   - Current bid and ask orders
   - Order prices and sizes
   - Recent trade history

2. **Bot analysis output** showing:
   - Current Bitcoin price
   - Calculated option values
   - Trading signals (BUY/SELL/HOLD)

3. **Market activity** including:
   - New orders being placed
   - Trades being executed
   - Order book updates

## Configuration

You can modify these parameters in `blackscholes.py`:

- `ASSET_ID`: Cryptocurrency to trade (default: "bitcoin")
- `VS_CURRENCY`: Quote currency (default: "usd")
- `RISK_FREE_RATE`: Risk-free interest rate (default: 0.05)
- `VOLATILITY`: Asset volatility (default: 0.70)
- `TIME_TO_EXPIRATION`: Option time to expiry (default: 1/365 year)
- `BOT_TRADE_SIZE`: Size of bot trades (default: 0.01 BTC)
- `SIMULATION_SPEED`: Speed multiplier for simulation (default: 1)

## How It Works

### 1. Price Fetching
- Bot fetches real-time Bitcoin prices from CoinGecko API
- Updates every 15 seconds (configurable)

### 2. Option Pricing
- Uses Black-Scholes formula to calculate call option values
- Compares option premium to underlying asset price
- Generates trading signals based on premium ratios

### 3. Order Management
- Places buy/sell orders based on signals
- Maintains an order book with bids and asks
- Matches orders when prices cross

### 4. Market Simulation
- Simulates realistic market activity
- Places random orders around current market prices
- Creates a dynamic trading environment

## Stopping the Application

Press `Ctrl+C` to stop the application gracefully. The bot will:
- Stop fetching prices
- Stop placing new orders
- Close all threads
- Display confirmation message

## Troubleshooting

### Common Issues

1. **API Rate Limits**: If you see API errors, the bot will continue with the last known price
2. **Network Issues**: Check your internet connection if price fetching fails
3. **Dependency Issues**: Ensure all packages are installed with `pip install -r requirements.txt`

### Error Messages

- **"Error fetching price"**: API call failed, check internet connection
- **Import errors**: Run `pip install -r requirements.txt`
- **Permission errors**: Ensure you have write access to the directory

## Educational Value

This project demonstrates:
- **Mathematical finance** concepts in practice
- **Real-time data processing** with APIs
- **Multi-threaded programming** in Python
- **Financial market simulation** techniques
- **Option pricing models** and their applications

## Disclaimer

⚠️ **This is a simulation project for educational purposes only.**
- No real money is involved
- Not intended for actual trading
- Use at your own risk
- Always do your own research before making financial decisions

**Happy Trading! 🚀📈**

import yfinance as yf
import pandas as pd
from scipy.stats import linregress

# Stock and market index
stock_ticker = "TCS.NS"     # Infosys
market_ticker = "^NSEI"      # Nifty 50

# Download 5 years of weekly data
stock = yf.download(stock_ticker, period="5y", interval="1wk", auto_adjust=True)
market = yf.download(market_ticker, period="5y", interval="1wk", auto_adjust=True)

# Calculate returns
stock_returns = stock["Close"].pct_change().dropna()
market_returns = market["Close"].pct_change().dropna()

# Align dates
data = pd.concat([stock_returns, market_returns], axis=1).dropna()
data.columns = ["Stock", "Market"]

# Regression
slope, intercept, r_value, p_value, std_err = linregress(
    data["Market"],
    data["Stock"]
)

beta = slope

print(f"Beta of {stock_ticker}: {beta:.3f}")

ticker = yf.Ticker(stock_ticker )

debt = ticker.balance_sheet.loc["Total Debt"].iloc[0]
equity = ticker.balance_sheet.loc["Stockholders Equity"].iloc[0]

de_ratio = debt / equity

print(f"D/E Ratio: {de_ratio:.2f}")

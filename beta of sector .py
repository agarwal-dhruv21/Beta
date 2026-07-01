import yfinance as yf
import statistics
from scipy.stats import linregress
import pandas as pd

tax_rate = .25
n = int(input("Enter number of comparable companies: "))
market_ticker = "^NSEI"
market = yf.download(market_ticker, period="5y", interval="1wk", auto_adjust=True)
market_returns = market["Close"].pct_change().dropna()
unlevered_betas = []

for i in range(n):
    print(f"\nCompany {i+1}")
    
    stock_ticker = input("Enter Yahoo Finance ticker (e.g. INFY.NS): ")
    
    stock = yf.download(stock_ticker, period="5y", interval="1wk", auto_adjust=True)
   

    stock_returns = stock["Close"].pct_change().dropna()
    
    data = pd.concat([stock_returns, market_returns], axis=1).dropna()
    data.columns = ["Stock", "Market"]

    slope, intercept, r_value, p_value, std_err = linregress(
    data["Market"],
    data["Stock"])
    beta = slope
    
    ticker = yf.Ticker(stock_ticker )

    debt = ticker.balance_sheet.loc["Total Debt"].iloc[0]
    equity = ticker.balance_sheet.loc["Stockholders Equity"].iloc[0]

    de_ratio = debt / equity
    unlevered_betas.append(beta / (1 + (1 - tax_rate) * de_ratio))
    
mean_beta = statistics.mean(unlevered_betas)
median_beta = statistics.median(unlevered_betas)
print(f"Mean Unlevered Beta   : {mean_beta:.4f}")
print(f"Median Unlevered Beta : {median_beta:.4f}")
print(2)

    
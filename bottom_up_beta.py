import yfinance as yf
import statistics
from scipy.stats import linregress
import pandas as pd

df = pd.read_excel("beta_python.xlsx")
tax_rate=.25
market_ticker = "^NSEI"
market = yf.download(market_ticker, period="5y", interval="1wk", auto_adjust=True)
market_returns = market["Close"].pct_change().dropna()
sector_contribution=[]

for sector in df.columns:

    weight = df[sector].iloc[-1]
    companies = (
        df[sector]
        .iloc[:-1]
        .dropna()
        .tolist()
    )
    unlevered_betas = []
    for stock_ticker in companies:   
       
        stock = yf.download(stock_ticker, period="5y", interval="1wk", auto_adjust=True)

        stock_returns = stock["Close"].pct_change().dropna()
        
        data = pd.concat([stock_returns, market_returns], axis=1).dropna()
        data.columns = ["Stock", "Market"]

        slope, intercept, r_value, p_value, std_err = linregress(
            data["Market"],
            data["Stock"]
        )
        beta = slope

        ticker = yf.Ticker(stock_ticker)

        debt = ticker.balance_sheet.loc["Total Debt"].iloc[0]
        equity = ticker.balance_sheet.loc["Stockholders Equity"].iloc[0]

        de_ratio = debt / equity
        print(de_ratio)
        unlevered_betas.append(beta / (1 + (1 - tax_rate) * de_ratio))
        print(unlevered_betas[-1])
    mean_beta = statistics.mean(unlevered_betas)
    sector_contribution.append(mean_beta * weight)
    
print(f"bottom up beta = {sum(sector_contribution):.4f}")     
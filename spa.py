import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

available_stocks = {
    "1": "AAPL",
    "2": "MSFT",
    "3": "TSLA",
    "4": "GOOGL",
    "5": "AMZN",
    "6": "NVDA",
    "7": "META",
    "8": "JPM",
    "9": "NFLX",
    "10": "AMD"
}

print("Available stocks:")
for key, value in available_stocks.items():
    print(f"{key}. {value}")

user_choice = input("Choose stock numbers separated by commas (e.g. 1,3,5): ")

selected_keys = [x.strip() for x in user_choice.split(",")]
tickers = [available_stocks[k] for k in selected_keys if k in available_stocks]
portfolio_data = pd.DataFrame()

if not tickers:
    print("No valid stocks selected.")
    exit()

results = []

# 2% / year
risk_free_rate = 0.02

for t in tickers:
    data = yf.download(t, start="2023-01-01", end="2024-01-01")

    close = data["Close"].squeeze()
    daily_return = close.pct_change()

    normalized = close / close.iloc[0]
    portfolio_data[t] = normalized

    total_return = ((data['Close'].iloc[-1] / data['Close'].iloc[0]) - 1).item() * 100
    volatility = daily_return.std() * 100
    # Sharpe Ratio
    sharpe = (daily_return.mean() * 252 - risk_free_rate) / (daily_return.std() * (252 ** 0.5))

    results.append({
        "Ticker": t,
        "Total Return (%)": total_return,
        "Volatility (%)": volatility,
        "Sharpe Ratio": sharpe
    })

# średnia = portfel
portfolio_data["Portfolio"] = portfolio_data.mean(axis=1)
# wykres
plt.figure()

for t in tickers:
    plt.plot(portfolio_data.index, portfolio_data[t], label=t)

plt.plot(portfolio_data.index, portfolio_data["Portfolio"], label="Portfolio", linewidth=3)

plt.title("Portfolio Performance Over Time")
plt.xlabel("Date")
plt.ylabel("Normalized Value")

plt.legend()
plt.show()

df = pd.DataFrame(results)
df = df.sort_values(by="Total Return (%)", ascending=False)

print(df)

plt.figure()
plt.bar(df["Ticker"], df["Total Return (%)"])
plt.axhline(0)
plt.title("Portfolio Total Return")
plt.xlabel("Stocks")
plt.ylabel("Return (%)")
plt.show()
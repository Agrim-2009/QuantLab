
# ==========================================
# QuantLab - Financial Data Analysis
# Author: Agrim Johri
# ==========================================

from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


PROJECT_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = PROJECT_DIR / "data" / "processed"


def analyze_market_data(data, ticker="RELIANCE.NS"):

    print("\n" + "=" * 45)
    print("       QUANTLAB - DATA ANALYSIS")
    print("=" * 45)

    if data.empty:
        raise ValueError("Dataset is empty.")

    # Use adjusted prices for return analysis
    price_column = (
        "Adj Close" if "Adj Close" in data.columns else "Close"
    )

    prices = data[price_column].dropna()

    if len(prices) < 2:
        raise ValueError("Insufficient price data for analysis.")

    # Calculate daily returns
    daily_returns = prices.pct_change().dropna()

    # Calculate cumulative returns
    cumulative_returns = (1 + daily_returns).cumprod()

    # Annualized volatility
    annualized_volatility = (
        daily_returns.std() * np.sqrt(252)
    )

    # Annualized return (CAGR)
    years = (
        prices.index[-1] - prices.index[0]
    ).days / 365.25

    if years <= 0:
        raise ValueError("Invalid date range.")

    cagr = (
        (prices.iloc[-1] / prices.iloc[0]) ** (1 / years)
    ) - 1

    # Calculate maximum drawdown
    running_peak = prices.cummax()
    drawdown = (prices / running_peak) - 1
    maximum_drawdown = drawdown.min()

    # Display results
    print(f"\nTicker: {ticker}")
    print(f"Price column: {price_column}")
    print(f"Total observations: {len(prices)}")

    print("\nPERFORMANCE STATISTICS")
    print("-" * 35)

    print(f"Total Return: {cumulative_returns.iloc[-1] - 1:.2%}")
    print(f"CAGR: {cagr:.2%}")
    print(f"Annualized Volatility: {annualized_volatility:.2%}")
    print(f"Maximum Drawdown: {maximum_drawdown:.2%}")

    print("\nDAILY RETURN STATISTICS")
    print("-" * 35)

    print(f"Average Daily Return: {daily_returns.mean():.4%}")
    print(f"Best Daily Return: {daily_returns.max():.2%}")
    print(f"Worst Daily Return: {daily_returns.min():.2%}")

    # Create output directory
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # Create charts
    fig, axes = plt.subplots(
        2, 1,
        figsize=(12, 8),
        sharex=True
    )

    # Adjusted price chart
    axes[0].plot(prices.index, prices)
    axes[0].set_title(f"{ticker} - Historical Price")
    axes[0].set_ylabel("Price")
    axes[0].grid(True)

    # Daily trading volume
    if "Volume" in data.columns:
        axes[1].bar(data.index, data["Volume"], width=1)
        axes[1].set_title("Trading Volume")
        axes[1].set_ylabel("Volume")
        axes[1].grid(True)

    plt.tight_layout()

    chart_path = OUTPUT_DIR / f"{ticker}_analysis.png"

    plt.savefig(chart_path, dpi=150)
    plt.close()

    print(f"\nChart saved to: {chart_path}")

    return {
        "daily_returns": daily_returns,
        "cumulative_returns": cumulative_returns,
        "cagr": cagr,
        "annualized_volatility": annualized_volatility,
        "maximum_drawdown": maximum_drawdown
    }

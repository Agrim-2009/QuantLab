# ==========================================
# QuantLab - Main Application
# Author: Agrim Johri
# ==========================================

from pathlib import Path
import pandas as pd

from data.data_loader import load_historical_data
from analysis.data_analysis import analyze_market_data
from analysis.performance import calculate_performance
from strategies.sma_crossover import generate_signals
from engine.execution import run_backtest


def main():

    print("=" * 55)
    print("                    QUANTLAB")
    print("         Quantitative Backtesting Engine")
    print("=" * 55)

    # Configuration
    ticker = "RELIANCE.NS"
    initial_capital = 100000
    short_window = 20
    long_window = 50
    transaction_cost = 0.001

    # Step 1: Download historical data
    print("\n[1/5] Downloading historical data...")

    data = load_historical_data(
        ticker=ticker,
        period="5y",
        interval="1d"
    )

    # Step 2: Display dataset information
    print("\n[2/5] Dataset information:")
    data.info()

    # Step 3: Analyze market data
    print("\n[3/5] Analyzing market data...")

    analyze_market_data(
        data,
        ticker=ticker
    )

    # Step 4: Generate trading signals
    print("\n[4/5] Generating SMA crossover signals...")

    signals = generate_signals(
        data,
        short_window=short_window,
        long_window=long_window
    )

    # Step 5: Run backtest
    print("\n[5/5] Running backtest...")

    equity_curve, trades, portfolio = run_backtest(
        data=data,
        signals=signals,
        initial_capital=initial_capital,
        transaction_cost=transaction_cost
    )

    # Calculate performance metrics
    performance = calculate_performance(
        equity_curve=equity_curve,
        trades=trades,
        initial_capital=initial_capital,
        risk_free_rate=0.0
    )

    # Save results
    output_dir = Path(__file__).resolve().parent / "data" / "processed"
    output_dir.mkdir(parents=True, exist_ok=True)

    equity_file = output_dir / f"{ticker}_equity_curve.csv"
    trades_file = output_dir / f"{ticker}_trade_history.csv"
    performance_file = output_dir / f"{ticker}_performance.csv"

    equity_curve.to_csv(equity_file)
    trades.to_csv(trades_file, index=False)

    pd.DataFrame(
        performance.items(),
        columns=["Metric", "Value"]
    ).to_csv(performance_file, index=False)

    # Display results
    print("\n" + "=" * 55)
    print("                 BACKTEST RESULTS")
    print("=" * 55)

    print(f"Ticker:                 {ticker}")
    print(f"Initial Capital:        Rs. {initial_capital:,.2f}")
    print(
        f"Final Portfolio Value:  "
        f"Rs. {performance['Final Portfolio Value']:,.2f}"
    )

    print("\nPERFORMANCE METRICS")
    print("-" * 55)

    for metric, value in performance.items():

        if metric in ["Initial Capital", "Final Portfolio Value"]:
            continue

        if value is None:
            formatted_value = "N/A"
        elif isinstance(value, (int, float)):
            formatted_value = f"{value:,.4f}"
        else:
            formatted_value = str(value)

        print(f"{metric:<35} {formatted_value}")

    print("\nPORTFOLIO DETAILS")
    print("-" * 55)

    print(f"Total Trade Orders:     {len(trades)}")
    print(f"Total Transaction Fees: Rs. {portfolio.total_fees:,.2f}")
    print(f"Remaining Cash:         Rs. {portfolio.cash:,.2f}")
    print(f"Shares Held:            {portfolio.shares}")

    print("\nSAVED FILES")
    print("-" * 55)

    print(f"Equity Curve:  {equity_file}")
    print(f"Trade History: {trades_file}")
    print(f"Performance:   {performance_file}")

    print("\nQuantLab backtest completed successfully!")


if __name__ == "__main__":
    main()

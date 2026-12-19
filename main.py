
# ==========================================
# QuantLab - Main Application
# Author: Agrim Johri
# ==========================================

from pathlib import Path

from data.data_loader import load_historical_data
from analysis.data_analysis import analyze_market_data
from strategies.sma_crossover import generate_signals
from engine.execution import run_backtest


def main():

    print("=" * 50)
    print("                  QUANTLAB")
    print("       Quantitative Backtesting Engine")
    print("=" * 50)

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

    # Step 3: Analyze historical data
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

    # Save results
    output_dir = Path(__file__).resolve().parent / "data" / "processed"
    output_dir.mkdir(parents=True, exist_ok=True)

    equity_file = output_dir / f"{ticker}_equity_curve.csv"
    trades_file = output_dir / f"{ticker}_trade_history.csv"

    equity_curve.to_csv(equity_file)
    trades.to_csv(trades_file, index=False)

    # Calculate basic performance
    final_value = equity_curve["Portfolio Value"].iloc[-1]
    total_return = (
        (final_value - initial_capital) / initial_capital
    ) * 100

    # Display results
    print("\n" + "=" * 50)
    print("             BACKTEST RESULTS")
    print("=" * 50)

    print(f"Ticker:                 {ticker}")
    print(f"Initial Capital:        Rs. {initial_capital:,.2f}")
    print(f"Final Portfolio Value:  Rs. {final_value:,.2f}")
    print(f"Total Return:           {total_return:.2f}%")
    print(f"Total Trades:           {len(trades)}")
    print(f"Total Transaction Fees: Rs. {portfolio.total_fees:,.2f}")
    print(f"Remaining Cash:         Rs. {portfolio.cash:,.2f}")
    print(f"Shares Held:            {portfolio.shares}")

    print("\nSaved files:")
    print(f"Equity Curve: {equity_file}")
    print(f"Trade History: {trades_file}")

    print("\nQuantLab backtest completed successfully!")


if __name__ == "__main__":
    main()

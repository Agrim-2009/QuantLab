
import math
import pandas as pd

from engine.portfolio import Portfolio


def run_backtest(
    data,
    signals,
    initial_capital=100000,
    transaction_cost=0.001
):
    # Validate input data
    required_columns = ["Open", "Close"]

    for column in required_columns:
        if column not in data.columns:
            raise ValueError(f"Missing required column: {column}")

    if "Signal" not in signals.columns:
        raise ValueError("Signals must contain a 'Signal' column.")

    if data.empty or signals.empty:
        raise ValueError("Data and signals cannot be empty.")

    if not data.index.equals(signals.index):
        raise ValueError("Data and signals must have matching indexes.")

    if signals["Signal"].isna().any():
        raise ValueError("Signals cannot contain missing values.")

    if not signals["Signal"].isin([0, 1]).all():
        raise ValueError("Signals must contain only 0 or 1.")

    portfolio = Portfolio(
        initial_capital=initial_capital,
        transaction_cost=transaction_cost
    )

    # Use adjusted prices when Yahoo Finance provides them.
    # Adjust Open using the same adjustment factor as Close.
    if "Adj Close" in data.columns:
        adjustment_factor = data["Adj Close"] / data["Close"]
    else:
        adjustment_factor = pd.Series(1.0, index=data.index)

    adjusted_open = data["Open"] * adjustment_factor
    adjusted_close = data["Close"] * adjustment_factor

    if (
        not adjusted_open.map(math.isfinite).all()
        or not adjusted_close.map(math.isfinite).all()
        or (adjusted_open <= 0).any()
        or (adjusted_close <= 0).any()
    ):
        raise ValueError("Prices must be positive and finite.")

    equity_records = []

    for i in range(len(data)):
        date = data.index[i]

        # Execute yesterday's signal at today's opening price.
        if i > 0:
            previous_signal = int(signals["Signal"].iloc[i - 1])
            execution_price = float(adjusted_open.iloc[i])

            if previous_signal == 1 and portfolio.shares == 0:
                portfolio.buy_all(execution_price, date)

            elif previous_signal == 0 and portfolio.shares > 0:
                portfolio.sell_all(execution_price, date)

        closing_price = float(adjusted_close.iloc[i])

        equity_records.append({
            "Date": date,
            "Signal": int(signals["Signal"].iloc[i]),
            "Cash": portfolio.cash,
            "Shares": portfolio.shares,
            "Close": closing_price,
            "Portfolio Value": portfolio.get_portfolio_value(
                closing_price
            )
        })

    equity_curve = pd.DataFrame(equity_records)
    equity_curve = equity_curve.set_index("Date")

    trades = pd.DataFrame(portfolio.trade_history)

    return equity_curve, trades, portfolio

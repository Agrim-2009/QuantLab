import math
import pandas as pd


def calculate_performance(
    equity_curve,
    trades,
    initial_capital,
    risk_free_rate=0.0
):
    # Validate inputs
    if equity_curve.empty:
        raise ValueError("Equity curve cannot be empty.")

    if initial_capital <= 0:
        raise ValueError("Initial capital must be positive.")

    if not 0 <= risk_free_rate < 1:
        raise ValueError("Risk-free rate must be between 0 and 1.")

    if "Portfolio Value" not in equity_curve.columns:
        raise ValueError("Equity curve must contain Portfolio Value.")

    equity = equity_curve["Portfolio Value"].astype(float)

    if (
        not equity.map(math.isfinite).all()
        or (equity <= 0).any()
    ):
        raise ValueError("Portfolio values must be positive and finite.")

    if not equity.index.is_monotonic_increasing:
        raise ValueError("Equity curve must be sorted by date.")

    # 1. Total return
    final_value = float(equity.iloc[-1])

    total_return = (
        (final_value / initial_capital) - 1
    ) * 100

    # 2. CAGR
    elapsed_days = (
        equity.index[-1] - equity.index[0]
    ).days

    if elapsed_days > 0:
        years = elapsed_days / 365.25
        cagr = (
            (final_value / initial_capital) ** (1 / years) - 1
        ) * 100
    else:
        cagr = 0.0

    # 3. Daily returns
    daily_returns = equity.pct_change().dropna()

    # 4. Annualized volatility
    annualized_volatility = (
        daily_returns.std(ddof=1) * math.sqrt(252) * 100
        if len(daily_returns) > 1 else 0.0
    )

    # 5. Sharpe ratio
    daily_risk_free_rate = (
        (1 + risk_free_rate) ** (1 / 252) - 1
    )

    excess_returns = daily_returns - daily_risk_free_rate
    daily_std = daily_returns.std(ddof=1)

    if len(daily_returns) > 1 and daily_std > 0:
        sharpe_ratio = (
            excess_returns.mean() / daily_std
        ) * math.sqrt(252)
    else:
        sharpe_ratio = 0.0

    # 6. Maximum drawdown
    running_peak = equity.cummax()
    drawdown = (equity / running_peak) - 1

    maximum_drawdown = drawdown.min() * 100

    # 7. Completed trade analysis
    completed_pnls = []

    if not trades.empty:
        required_columns = [
            "Action", "Shares", "Price", "Fee"
        ]

        missing = [
            column for column in required_columns
            if column not in trades.columns
        ]

        if missing:
            raise ValueError(
                f"Trade history missing columns: {missing}"
            )

        open_trade = None

        for _, trade in trades.iterrows():

            if trade["Action"] == "BUY":
                if open_trade is not None:
                    raise ValueError("Unexpected consecutive BUY orders.")

                open_trade = {
                    "shares": trade["Shares"],
                    "cost": (
                        trade["Shares"] * trade["Price"]
                        + trade["Fee"]
                    )
                }

            elif trade["Action"] == "SELL":
                if open_trade is None:
                    raise ValueError("SELL order without a BUY order.")

                if trade["Shares"] != open_trade["shares"]:
                    raise ValueError("Trade share quantities do not match.")

                sale_value = (
                    trade["Shares"] * trade["Price"]
                    - trade["Fee"]
                )

                pnl = sale_value - open_trade["cost"]
                completed_pnls.append(pnl)
                open_trade = None

            else:
                raise ValueError("Unknown trade action.")

    winning_trades = [
        pnl for pnl in completed_pnls if pnl > 0
    ]

    losing_trades = [
        pnl for pnl in completed_pnls if pnl < 0
    ]

    gross_profit = sum(winning_trades)
    gross_loss = abs(sum(losing_trades))

    if gross_loss > 0:
        profit_factor = gross_profit / gross_loss
    else:
        profit_factor = None

    win_rate = (
        len(winning_trades) / len(completed_pnls) * 100
        if completed_pnls else 0.0
    )

    average_win = (
        sum(winning_trades) / len(winning_trades)
        if winning_trades else 0.0
    )

    average_loss = (
        sum(losing_trades) / len(losing_trades)
        if losing_trades else 0.0
    )

    # Return all performance metrics
    return {
        "Initial Capital": float(initial_capital),
        "Final Portfolio Value": final_value,
        "Total Return (%)": total_return,
        "CAGR (%)": cagr,
        "Annualized Volatility (%)": annualized_volatility,
        "Sharpe Ratio": sharpe_ratio,
        "Maximum Drawdown (%)": maximum_drawdown,
        "Completed Trades": len(completed_pnls),
        "Winning Trades": len(winning_trades),
        "Losing Trades": len(losing_trades),
        "Win Rate (%)": win_rate,
        "Profit Factor": profit_factor,
        "Average Winning Trade": average_win,
        "Average Losing Trade": average_loss
    }

import pandas as pd
import pytest

from engine.execution import run_backtest


@pytest.fixture
def sample_data():
    dates = pd.date_range("2025-01-01", periods=5, freq="D")

    data = pd.DataFrame({
        "Open": [100, 105, 110, 115, 120],
        "High": [105, 110, 115, 120, 125],
        "Low": [95, 100, 105, 110, 115],
        "Close": [102, 108, 112, 118, 123],
        "Volume": [1000, 1000, 1000, 1000, 1000]
    }, index=dates)

    return data


@pytest.fixture
def sample_signals(sample_data):
    return pd.DataFrame({
        "Signal": [0, 1, 1, 0, 0]
    }, index=sample_data.index)


def test_backtest_runs(sample_data, sample_signals):
    equity, trades, portfolio = run_backtest(
        sample_data,
        sample_signals
    )

    assert len(equity) == 5
    assert not trades.empty
    assert portfolio is not None


def test_buy_executes_next_day_open(sample_data, sample_signals):
    equity, trades, portfolio = run_backtest(
        sample_data,
        sample_signals
    )

    first_trade = trades.iloc[0]

    assert first_trade["Action"] == "BUY"
    assert first_trade["Price"] == 110


def test_sell_executes_next_day_open(sample_data, sample_signals):
    equity, trades, portfolio = run_backtest(
        sample_data,
        sample_signals
    )

    sell_trade = trades[
        trades["Action"] == "SELL"
    ].iloc[0]

    assert sell_trade["Price"] == 120


def test_equity_curve_contains_required_columns(
    sample_data, sample_signals
):
    equity, trades, portfolio = run_backtest(
        sample_data,
        sample_signals
    )

    required_columns = [
        "Signal",
        "Cash",
        "Shares",
        "Close",
        "Portfolio Value"
    ]

    for column in required_columns:
        assert column in equity.columns


def test_invalid_signal_rejected(sample_data):
    invalid_signals = pd.DataFrame({
        "Signal": [0, 1, 2, 0, 0]
    }, index=sample_data.index)

    with pytest.raises(ValueError):
        run_backtest(sample_data, invalid_signals)


def test_mismatched_indexes_rejected(sample_data):
    signals = pd.DataFrame({
        "Signal": [0, 1, 1, 0, 0]
    }, index=pd.date_range("2025-02-01", periods=5))

    with pytest.raises(ValueError):
        run_backtest(sample_data, signals)

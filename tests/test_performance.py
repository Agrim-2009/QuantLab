import pandas as pd
import pytest

from analysis.performance import calculate_performance


@pytest.fixture
def sample_equity():
    dates = pd.date_range("2025-01-01", periods=4, freq="D")

    return pd.DataFrame({
        "Portfolio Value": [100000, 110000, 99000, 108900]
    }, index=dates)


@pytest.fixture
def sample_trades():
    return pd.DataFrame([
        {
            "Action": "BUY",
            "Shares": 10,
            "Price": 100,
            "Fee": 1
        },
        {
            "Action": "SELL",
            "Shares": 10,
            "Price": 120,
            "Fee": 1
        },
        {
            "Action": "BUY",
            "Shares": 5,
            "Price": 100,
            "Fee": 0.5
        },
        {
            "Action": "SELL",
            "Shares": 5,
            "Price": 90,
            "Fee": 0.45
        }
    ])


def test_total_return(sample_equity):
    results = calculate_performance(
        sample_equity, pd.DataFrame(), 100000
    )

    assert results["Total Return (%)"] == pytest.approx(8.9)


def test_cagr(sample_equity):
    results = calculate_performance(
        sample_equity, pd.DataFrame(), 100000
    )

    expected = (
        (108900 / 100000) ** (365.25 / 3) - 1
    ) * 100

    assert results["CAGR (%)"] == pytest.approx(expected)


def test_maximum_drawdown(sample_equity):
    results = calculate_performance(
        sample_equity, pd.DataFrame(), 100000
    )

    assert results["Maximum Drawdown (%)"] == pytest.approx(-10.0)


def test_annualized_volatility(sample_equity):
    results = calculate_performance(
        sample_equity, pd.DataFrame(), 100000
    )

    daily_returns = sample_equity["Portfolio Value"].pct_change().dropna()
    expected = daily_returns.std(ddof=1) * (252 ** 0.5) * 100

    assert results["Annualized Volatility (%)"] == pytest.approx(expected)


def test_sharpe_ratio(sample_equity):
    results = calculate_performance(
        sample_equity, pd.DataFrame(), 100000
    )

    daily_returns = sample_equity["Portfolio Value"].pct_change().dropna()
    expected = (
        daily_returns.mean() / daily_returns.std(ddof=1)
    ) * (252 ** 0.5)

    assert results["Sharpe Ratio"] == pytest.approx(expected)


def test_completed_trade_statistics(sample_equity, sample_trades):
    results = calculate_performance(
        sample_equity, sample_trades, 100000
    )

    assert results["Completed Trades"] == 2
    assert results["Winning Trades"] == 1
    assert results["Losing Trades"] == 1
    assert results["Win Rate (%)"] == pytest.approx(50.0)

    assert results["Average Winning Trade"] == pytest.approx(198.0)
    assert results["Average Losing Trade"] == pytest.approx(-50.95)

    assert results["Profit Factor"] == pytest.approx(198 / 50.95)


def test_open_position_not_counted_as_completed(sample_equity):
    open_trade = pd.DataFrame([
        {
            "Action": "BUY",
            "Shares": 10,
            "Price": 100,
            "Fee": 1
        }
    ])

    results = calculate_performance(
        sample_equity, open_trade, 100000
    )

    assert results["Completed Trades"] == 0
    assert results["Win Rate (%)"] == 0


def test_empty_trades(sample_equity):
    results = calculate_performance(
        sample_equity, pd.DataFrame(), 100000
    )

    assert results["Completed Trades"] == 0
    assert results["Profit Factor"] is None


def test_invalid_initial_capital(sample_equity):
    with pytest.raises(ValueError):
        calculate_performance(
            sample_equity, pd.DataFrame(), -100000
        )


def test_invalid_equity_values(sample_equity):
    sample_equity.iloc[1, 0] = -100

    with pytest.raises(ValueError):
        calculate_performance(
            sample_equity, pd.DataFrame(), 100000
        )


def test_invalid_risk_free_rate(sample_equity):
    with pytest.raises(ValueError):
        calculate_performance(
            sample_equity,
            pd.DataFrame(),
            100000,
            risk_free_rate=1.5
        )


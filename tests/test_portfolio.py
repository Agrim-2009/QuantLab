
import pytest

from engine.portfolio import Portfolio


def test_portfolio_initialization():

    portfolio = Portfolio(initial_capital=100000)

    assert portfolio.cash == 100000
    assert portfolio.shares == 0
    assert portfolio.total_fees == 0


def test_buy_shares():

    portfolio = Portfolio(
        initial_capital=100000,
        transaction_cost=0.001
    )

    result = portfolio.buy_all(1000)

    assert result is True
    assert portfolio.shares == 99
    assert portfolio.cash == pytest.approx(901)


def test_sell_shares():

    portfolio = Portfolio(
        initial_capital=100000,
        transaction_cost=0.001
    )

    portfolio.buy_all(1000)
    portfolio.sell_all(1100)

    assert portfolio.shares == 0
    assert portfolio.cash == pytest.approx(109692.1)


def test_portfolio_value():

    portfolio = Portfolio(initial_capital=100000)

    portfolio.buy_all(1000)

    value = portfolio.get_portfolio_value(1100)

    assert value == pytest.approx(109801)


def test_no_duplicate_buy():

    portfolio = Portfolio(initial_capital=100000)

    portfolio.buy_all(1000)

    result = portfolio.buy_all(1000)

    assert result is False


def test_invalid_price():

    portfolio = Portfolio(initial_capital=100000)

    with pytest.raises(ValueError):
        portfolio.buy_all(-100)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])

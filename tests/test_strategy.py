
import pandas as pd

from strategies.sma_crossover import generate_signals


def test_sma_crossover():

    dates = pd.date_range(
        start="2025-01-01",
        periods=100,
        freq="B"
    )

    prices = [100 + i for i in range(100)]

    data = pd.DataFrame(
        {
            "Close": prices
        },
        index=dates
    )

    results = generate_signals(
        data,
        short_window=5,
        long_window=10
    )

    assert "SMA_Short" in results.columns
    assert "SMA_Long" in results.columns
    assert "Signal" in results.columns
    assert "Position" in results.columns

    assert results["Signal"].iloc[-1] == 1

    assert results["Position"].iloc[-1] == 0

    print("SMA strategy test passed!")


if __name__ == "__main__":
    test_sma_crossover()
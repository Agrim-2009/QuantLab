
# ==========================================
# QuantLab - SMA Crossover Strategy
# Author: Agrim Johri
# ==========================================

import pandas as pd


def generate_signals(data, short_window=20, long_window=50):

    """
    Generate trading signals using SMA crossover.

    Signal:
        1 = Buy / Hold
        0 = Sell / Stay in cash

    Parameters:
        data: Historical OHLCV DataFrame
        short_window: Short moving average period
        long_window: Long moving average period

    Returns:
        pandas.DataFrame: Moving averages and trading signals.
    """

    if short_window <= 0 or long_window <= 0:
        raise ValueError("Moving average periods must be positive.")

    if short_window >= long_window:
        raise ValueError(
            "Short window must be smaller than long window."
        )

    if data.empty:
        raise ValueError("Input dataset is empty.")

    price_column = (
        "Adj Close" if "Adj Close" in data.columns else "Close"
    )

    prices = data[price_column].astype(float)

    if prices.isna().any() or (prices <= 0).any():
        raise ValueError("Price data contains invalid values.")

    results = pd.DataFrame(index=data.index)

    # Calculate moving averages
    results["SMA_Short"] = prices.rolling(
        window=short_window,
        min_periods=short_window
    ).mean()

    results["SMA_Long"] = prices.rolling(
        window=long_window,
        min_periods=long_window
    ).mean()

    # Generate signals
    results["Signal"] = 0

    results.loc[
        results["SMA_Short"] > results["SMA_Long"],
        "Signal"
    ] = 1

    # Detect crossover events
    results["Position"] = results["Signal"].diff()

    results["Position"] = results["Position"].fillna(0)

    return results

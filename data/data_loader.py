
# ==========================================
# QuantLab - Historical Market Data Loader
# Author: Agrim Johri
# ==========================================

from pathlib import Path

import pandas as pd
import yfinance as yf


# Project directories
DATA_DIR = Path(__file__).resolve().parent
HISTORICAL_DIR = DATA_DIR / "historical"


def load_historical_data(
    ticker="RELIANCE.NS",
    period="5y",
    interval="1d"
):
    """
    Download, validate and save historical market data.

    Parameters:
        ticker (str): Stock ticker symbol.
        period (str): Historical period to download.
        interval (str): Data interval.

    Returns:
        pandas.DataFrame: Cleaned historical market data.
    """

    print(f"\nDownloading data for {ticker}...")

    # Download historical data
    try:
        stock = yf.Ticker(ticker)

        data = stock.history(
            period=period,
            interval=interval,
            auto_adjust=False,
            actions=False
        )

    except Exception as error:
        raise RuntimeError(
            f"Failed to download data for {ticker}: {error}"
        ) from error

    # Check whether data was returned
    if data.empty:
        raise ValueError(
            f"No historical data found for {ticker}."
        )

    print("Download successful.")

    # Required columns
    required_columns = [
        "Open",
        "High",
        "Low",
        "Close",
        "Volume"
    ]

    # Validate dataset structure
    missing_columns = [
        column for column in required_columns
        if column not in data.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    # Remove rows with missing required values
    data = data.dropna(subset=required_columns)

    # Remove duplicate dates
    data = data[~data.index.duplicated(keep="last")]

    # Sort data chronologically
    data = data.sort_index()

    # Validate OHLC price relationships
    invalid_prices = (
        (data["High"] < data["Low"])
        | (data["High"] < data["Open"])
        | (data["High"] < data["Close"])
        | (data["Low"] > data["Open"])
        | (data["Low"] > data["Close"])
        | (data["Low"] <= 0)
    )

    data = data.loc[~invalid_prices].copy()

    if data.empty:
        raise ValueError(
            "No valid historical records remain after cleaning."
        )

    # Create historical data directory
    HISTORICAL_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    # Save dataset
    filename = f"{ticker}_{period}_{interval}.csv"
    file_path = HISTORICAL_DIR / filename

    data.to_csv(file_path)

    # Display summary
    print("\nData processing completed!")
    print(f"Ticker: {ticker}")
    print(f"Total records: {len(data)}")
    print(f"Start date: {data.index.min()}")
    print(f"End date: {data.index.max()}")
    print(f"Saved to: {file_path}")

    return data

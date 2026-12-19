
# ==========================================
# QuantLab - Main Application
# Author: Agrim Johri
# ==========================================

from data.data_loader import load_historical_data
from analysis.data_analysis import analyze_market_data


def main():

    print("=" * 45)
    print("             QUANTLAB")
    print("   Quantitative Backtesting Engine")
    print("=" * 45)

    # Step 1: Download historical data
    data = load_historical_data(
        ticker="RELIANCE.NS",
        period="5y",
        interval="1d"
    )

    # Step 2: Display dataset information
    print("\nDataset information:")
    data.info()

    # Step 3: Analyze historical data
    results = analyze_market_data(
        data,
        ticker="RELIANCE.NS"
    )

    print("\nQuantLab analysis completed successfully!")


if __name__ == "__main__":
    main()

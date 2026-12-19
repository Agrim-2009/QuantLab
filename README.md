# QuantLab

### Quantitative Trading Strategy Backtesting Engine

QuantLab is a Python-based quantitative backtesting engine designed to download historical market data, generate trading signals, simulate portfolio execution and evaluate trading strategy performance.

The project focuses on modular architecture, realistic trade execution, transaction costs and performance analysis.

## Features

- **Historical Data:** Downloads historical stock market data using Yahoo Finance.
- **Data Processing:** Cleans and validates market data.
- **Technical Strategies:** Implements a Simple Moving Average (SMA) crossover strategy.
- **Portfolio Management:** Tracks cash, shares, portfolio value and transaction fees.
- **Trade Execution:** Executes signals at the next trading day's opening price to reduce look-ahead bias.
- **Transaction Costs:** Accounts for trading fees during portfolio execution.
- **Performance Analytics:** Calculates returns, CAGR, volatility, Sharpe ratio, maximum drawdown and trade statistics.
- **Automated Testing:** Uses pytest to validate core modules.
- **Data Export:** Saves equity curves, trade history and performance metrics as CSV files.

## Technology Stack

- Python
- Pandas
- NumPy
- Matplotlib
- yfinance
- pytest

## Project Structure

```text
QuantLab/
│
├── analysis/
│   ├── __init__.py
│   ├── data_analysis.py
│   └── performance.py
│
├── data/
│   ├── historical/
│   ├── processed/
│   ├── __init__.py
│   └── data_loader.py
│
├── engine/
│   ├── __init__.py
│   ├── portfolio.py
│   └── execution.py
│
├── strategies/
│   ├── __init__.py
│   └── sma_crossover.py
│
├── tests/
│   ├── test_strategy.py
│   ├── test_portfolio.py
│   ├── test_execution.py
│   └── test_performance.py
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Current Strategy

### SMA Crossover — 20/50

QuantLab currently implements a Simple Moving Average crossover strategy.

- Short-term SMA: 20 days
- Long-term SMA: 50 days
- Buy signal: Short SMA crosses above long SMA.
- Sell signal: Short SMA crosses below long SMA.

Signals generated using closing prices are executed at the next trading day's opening price.

## Backtesting Configuration

| Parameter | Value |
|---|---:|
| Stock | RELIANCE.NS |
| Historical Period | 5 Years |
| Interval | Daily |
| Initial Capital | ₹100,000 |
| Short SMA | 20 |
| Long SMA | 50 |
| Transaction Cost | 0.1% per transaction |

## Performance Metrics

QuantLab calculates:

- Total Return
- Compound Annual Growth Rate (CAGR)
- Annualized Volatility
- Sharpe Ratio
- Maximum Drawdown
- Completed Trades
- Winning and Losing Trades
- Win Rate
- Profit Factor
- Average Winning and Losing Trade

## Running the Project

### 1. Clone the repository

```bash
git clone https://github.com/Agrim-2009/QuantLab.git
cd QuantLab
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run QuantLab

```bash
python main.py
```

### 6. Run automated tests

```bash
python -m pytest -v
```

## Output Files

The application generates the following files inside `data/processed/`:

- `RELIANCE.NS_analysis.png` — Historical market analysis chart.
- `RELIANCE.NS_equity_curve.csv` — Portfolio value over time.
- `RELIANCE.NS_trade_history.csv` — Executed trade records.
- `RELIANCE.NS_performance.csv` — Calculated performance metrics.

Generated datasets and output files are excluded from Git through `.gitignore`.

## Current Limitations

QuantLab is an actively developing project.

The current implementation includes one trading strategy and has not yet implemented:

- Buy-and-hold benchmark comparison.
- Additional technical strategies such as RSI and MACD.
- Advanced position sizing and risk management.
- An interactive dashboard.
- Walk-forward validation and broader robustness testing.

The current SMA strategy is a research implementation, not a profitable trading system. Its historical performance should not be interpreted as an indication of future returns.

## Development Roadmap

- [x] Historical market data collection
- [x] Data cleaning and validation
- [x] SMA crossover strategy
- [x] Portfolio management
- [x] Trade execution engine
- [x] Transaction cost modelling
- [x] Equity curve generation
- [x] Performance analytics
- [x] Automated unit testing
- [ ] Buy-and-hold benchmark
- [ ] RSI and MACD strategies
- [ ] Risk management and position sizing
- [ ] Interactive dashboard
- [ ] Advanced backtesting validation

## Author

**Agrim Johri**

Computer Science Engineering Student | Python Developer | Aspiring Quantitative Developer

GitHub: [Agrim-2009](https://github.com/Agrim-2009)

---

*QuantLab — Building and testing quantitative trading strategies through code.*

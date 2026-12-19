
# ==========================================
# QuantLab - Portfolio Manager
# Author: Agrim Johri
# ==========================================

import math


class Portfolio:

    def __init__(
        self,
        initial_capital=100000,
        transaction_cost=0.001
    ):

        if initial_capital <= 0:
            raise ValueError("Initial capital must be positive.")

        if not 0 <= transaction_cost < 1:
            raise ValueError("Invalid transaction cost.")

        self.initial_capital = float(initial_capital)
        self.cash = float(initial_capital)
        self.shares = 0

        self.transaction_cost = transaction_cost
        self.total_fees = 0.0

        self.trade_history = []

    def buy_all(self, price, date=None):

        if price <= 0 or not math.isfinite(price):
            raise ValueError("Price must be positive and finite.")

        if self.shares > 0:
            return False

        # Calculate maximum affordable whole shares
        shares_to_buy = math.floor(
            self.cash / (price * (1 + self.transaction_cost))
        )

        if shares_to_buy < 1:
            return False

        gross_cost = shares_to_buy * price

        fee = gross_cost * self.transaction_cost

        total_cost = gross_cost + fee

        self.cash -= total_cost
        self.shares += shares_to_buy
        self.total_fees += fee

        self.trade_history.append({
            "Date": date,
            "Action": "BUY",
            "Shares": shares_to_buy,
            "Price": price,
            "Gross Value": gross_cost,
            "Fee": fee,
            "Cash Remaining": self.cash
        })

        return True

    def sell_all(self, price, date=None):

        if price <= 0 or not math.isfinite(price):
            raise ValueError("Price must be positive and finite.")

        if self.shares == 0:
            return False

        shares_to_sell = self.shares

        gross_value = shares_to_sell * price

        fee = gross_value * self.transaction_cost

        net_value = gross_value - fee

        self.cash += net_value
        self.shares = 0
        self.total_fees += fee

        self.trade_history.append({
            "Date": date,
            "Action": "SELL",
            "Shares": shares_to_sell,
            "Price": price,
            "Gross Value": gross_value,
            "Fee": fee,
            "Cash Remaining": self.cash
        })

        return True

    def get_market_value(self, current_price):

        return self.shares * current_price

    def get_portfolio_value(self, current_price):

        return self.cash + self.get_market_value(current_price)

    def get_position(self):

        return self.shares

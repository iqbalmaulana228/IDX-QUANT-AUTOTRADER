"""Minimal paper-only adapter placeholder for integration."""
class PaperAdapter:
    def __init__(self, starting_cash=100_000_000):
        self.cash = float(starting_cash)
        self.positions = {}
        self.orders = []

    def submit_order(self, symbol, side, quantity, price):
        if not symbol or quantity <= 0 or price <= 0:
            raise ValueError("Invalid paper order")
        order = {"symbol": symbol.upper(), "side": side.upper(), "quantity": int(quantity), "price": float(price), "status": "SIMULATED"}
        self.orders.append(order)
        return order

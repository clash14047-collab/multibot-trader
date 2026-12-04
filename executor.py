class PaperExecutor:
    def __init__(self):
        self.balance = 1000.0
        self.position = None # {'side': 'LONG', 'entry': 100, 'size': 0.1}
        self.pnl = 0.0
        self.trades = 0

    def execute(self, signal, price, size):
        if signal in ["LONG", "SHORT"] and not self.position:
            self.position = {"side": signal, "entry": price, "size": size}
            print(f"[EXECUTOR] Paper Trade OPENED: {signal} at {price}, Size: {size}")
            return True
        return False

    def update_pnl(self, current_price):
        if not self.position:
            return 0.0

        entry = self.position["entry"]
        size = self.position["size"]
        side = self.position["side"]

        if side == "LONG":
            unrealized_pnl = (current_price - entry) * size
        else:
            unrealized_pnl = (entry - current_price) * size

        return round(unrealized_pnl, 2)

    def close_position(self, current_price, reason="manual"):
        if not self.position:
            return
        pnl = self.update_pnl(current_price)
        self.balance += pnl
        self.trades += 1
        print(f"[EXECUTOR] Paper Trade CLOSED: {reason}. PnL: ${pnl}, New Balance: ${round(self.balance, 2)}")
        self.position = None

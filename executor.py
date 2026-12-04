class PaperExecutor:
    def __init__(self):
        self.balance = 1000.0
        self.position = None
        self.trades = 0

    def execute(self, signal, price, size):
        if signal in ["LONG", "SHORT"] and not self.position:
            sl_price = price * 0.99 if signal == "LONG" else price * 1.01
            tp_price = price * 1.02 if signal == "LONG" else price * 0.98
            self.position = {
                "side": signal,
                "entry": price,
                "size": size,
                "sl": sl_price,
                "tp": tp_price
            }
            print(f"[EXECUTOR] Paper Trade OPENED: {signal} at {price}, Size: {size}, SL: {round(sl_price,2)}, TP: {round(tp_price,2)}")
            return True
        return False

    def update_pnl(self, current_price):
        if not self.position:
            return 0.0
        entry = self.position["entry"]
        size = self.position["size"]
        side = self.position["side"]
        if side == "LONG":
            pnl = (current_price - entry) * size
        else:
            pnl = (entry - current_price) * size
        return round(pnl, 2)

    def check_exit(self, current_price, current_signal):
        if not self.position:
            return
        side = self.position["side"]
        sl = self.position["sl"]
        tp = self.position["tp"]
        pnl = self.update_pnl(current_price)
        
        reason = None
        if side == "LONG":
            if current_price <= sl: reason = "STOP LOSS"
            elif current_price >= tp: reason = "TAKE PROFIT"
        else:
            if current_price >= sl: reason = "STOP LOSS"
            elif current_price <= tp: reason = "TAKE PROFIT"
        
        if current_signal != side and current_signal != "WAIT":
            reason = "SIGNAL REVERSAL"
            
        if reason:
            self.balance += pnl
            self.trades += 1
            print(f"[EXECUTOR] Paper Trade CLOSED ({reason}): PnL: ${pnl}, New Balance: ${round(self.balance, 2)}")
            self.position = None

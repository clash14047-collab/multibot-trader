class RiskAgent:
    def calculate_position(self, balance: float, price: float, risk_pct: float = 0.005, sl_pct: float = 0.01) -> dict:
        risk_amount = balance * risk_pct
        sl_distance = price * sl_pct
        position_size = risk_amount / sl_distance if sl_distance > 0 else 0
        return {
            "position_size": round(position_size, 4),
            "risk_amount": round(risk_amount, 2)
        }

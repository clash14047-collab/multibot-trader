from technical_agent import TechnicalAgent
from volume_agent import VolumeAgent
from trend_agent import TrendAgent
from liquidity_agent import LiquidityAgent
from skeptic_agent import SkepticAgent

class PresidentAgent:
    def __init__(self):
        self.tech = TechnicalAgent()
        self.vol = VolumeAgent()
        self.trend = TrendAgent()
        self.liq = LiquidityAgent()
        self.skeptic = SkepticAgent()

    def decide(self, candles: list) -> dict:
        tech_res = self.tech.analyze(candles)
        vol_res = self.vol.analyze(candles)
        trend_res = self.trend.analyze(candles)
        liq_res = self.liq.analyze(candles)
        
        skeptic_res = self.skeptic.analyze(tech_res, vol_res, trend_res)
        if skeptic_res['status'] == 'VETO':
            return {"final_signal": "WAIT", "reason": f"VETO: {skeptic_res['reason']}"}
        
        signals = [tech_res['signal'], vol_res['signal'], trend_res['signal'], liq_res['signal']]
        long_count = signals.count("LONG")
        short_count = signals.count("SHORT")

        final_signal = "WAIT"
        reason = "No majority (needs 3 out of 4 votes)"

        if long_count >= 3:
            final_signal = "LONG"
            reason = "Majority vote: LONG"
        elif short_count >= 3:
            final_signal = "SHORT"
            reason = "Majority vote: SHORT"

        return {
            "final_signal": final_signal,
            "reason": reason,
            "tech": tech_res['signal'],
            "vol": vol_res['signal'],
            "trend": trend_res['signal'],
            "liq": liq_res['signal']
        }

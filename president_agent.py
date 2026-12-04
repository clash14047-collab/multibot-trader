from hyperliquid_info import HyperliquidInfo
from technical_agent import TechnicalAgent
from volume_agent import VolumeAgent

class PresidentAgent:
    def __init__(self):
        self.tech = TechnicalAgent()
        self.vol = VolumeAgent()

    def decide(self, candles: list) -> dict:
        tech_res = self.tech.analyze(candles)
        vol_res = self.vol.analyze(candles)

        tech_sig = tech_res['signal']
        vol_sig = vol_res['signal']

        final_signal = "WAIT"
        reason = "Agents disagree or no clear signal"

        if tech_sig == "LONG" and vol_sig == "LONG":
            final_signal = "LONG"
            reason = "Both Technical and Volume are BULLISH"
        elif tech_sig == "SHORT" and vol_sig == "SHORT":
            final_signal = "SHORT"
            reason = "Both Technical and Volume are BEARBSH"
        elif tech_sig == "LONG" and vol_sig == "WAIT":
            final_signal = "LONG"
            reason = "Technical is bullish, Volume is neutral"
        elif tech_sig == "SHORT" and vol_sig == "WAIT":
            final_signal = "SHORT"
            reason = "Technical is bearish, Volume is neutral"

        return {
            "final_signal": final_signal,
            "reason": reason,
            "technical_signal": tech_sig,
            "volume_signal": vol_sig
        }

if __name__ == "__main__":
    print("Fetching data for President Analysis...")
    hl = HyperliquidInfo(testnet=True)
    candles = hl.get_candles("BTC", interval="5m", lookback_hours=10)

    if len(candles) > 50:
        president = PresidentAgent()
        result = president.decide(candles)
        print("\n--- PRESIDENT FINAL DECISION ---")
        for key, value in result.items():
            print(f"{key}: {value}")
    else:
        print("Not enough data.")
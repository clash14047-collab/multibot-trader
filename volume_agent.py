import pandas as pd
from hyperliquid_info import HyperliquidInfo

class VolumeAgent:
    def __init__(self):
        pass

    def analyze(self, candles: list) -> dict:
        if len(candles) < 20:
            return {"signal": "WAIT", "reason": "Not enough data (need 20 candles)"}

        df = pd.DataFrame(candles)
        df['v'] = pd.to_numeric(df['v'])
        df['c'] = pd.to_numeric(df['c'])

        avg_volume = df['v'].rolling(window=20).mean().iloc[-1]
        last_volume = df['v'].iloc[-1]
        last_close = df['c'].iloc[-1]
        prev_close = df['c'].iloc[-2]

        volume_ratio = last_volume / avg_volume if avg_volume > 0 else 0

        signal = "WAIT"
        reason = "Normal volume"
        is_spike = volume_ratio > 1.5

        if is_spike:
            if last_close > prev_close:
                signal = "LONG"
                reason = f"Volume Spike ({volume_ratio:.2f}x avg) with price going UP"
            elif last_close < prev_close:
                signal = "SHORT"
                reason = f"Volume Spike ({volume_ratio:.2f}x avg) with price going DOWN"

        return {
            "signal": signal,
            "reason": reason,
            "price": last_close,
            "volume_ratio": round(volume_ratio, 2),
            "is_spike": is_spike
        }

if __name__ == "__main__":
    print("Fetching data for Volume Analysis...")
    hl = HyperliquidInfo(testnet=True)
    candles = hl.get_candles("BTC", interval="5m", lookback_hours=2)

    if len(candles) > 0:
        agent = VolumeAgent()
        result = agent.analyze(candles)
        print("\n--- Volume Analysis Result ---")
        for key, value in result.items():
            print(f"{key}: {value}")
    else:
        print("Failed to fetch candles.")
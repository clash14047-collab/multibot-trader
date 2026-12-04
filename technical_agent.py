import pandas as pd
import ta
from hyperliquid_info import HyperliquidInfo

class TechnicalAgent:
    def __init__(self):
        pass

    def analyze(self, candles: list) -> dict:
        if len(candles) < 50:
            return {"signal": "WAIT", "reason": "Not enough data (need 50 candles)"}

        df = pd.DataFrame(candles)
        df['rsi'] = ta.momentum.RSIIndicator(pd.to_numeric(df['c']), window=14).rsi()
        df['ema_20'] = ta.trend.EMAIndicator(pd.to_numeric(df['c']), window=20).ema_indicator()
        df['ema_50'] = ta.trend.EMAIndicator(pd.to_numeric(df['c']), window=50).ema_indicator()

        last_rsi = df['rsi'].iloc[-1]
        last_ema20 = df['ema_20'].iloc[-1]
        last_ema50 = df['ema_50'].iloc[-1]
        last_close = float(df['c'].iloc[-1])

        signal = "WAIT"
        reason = "No clear trend"

        if last_ema20 > last_ema50 and last_rsi < 70 and last_rsi > 50:
            signal = "LONG"
            reason = f"EMA20 > EMA50 & RSI ({last_rsi:.1f}) is bullish"
        elif last_ema20 < last_ema50 and last_rsi > 30 and last_rsi < 50:
            signal = "SHORT"
            reason = f"EMA20 < EMA50 & RSI ({last_rsi:.1f}) is bearish"

        return {
            "signal": signal,
            "reason": reason,
            "price": last_close,
            "rsi": round(last_rsi, 2),
            "ema20": round(last_ema20, 2),
            "ema50": round(last_ema50, 2)
        }

if __name__ == "__main__":
    print("Fetching data for Technical Analysis...")
    hl = HyperliquidInfo(testnet=True)
    candles = hl.get_candles("BTC", interval="5m", lookback_hours=10)

    if len(candles) > 0:
        agent = TechnicalAgent()
        result = agent.analyze(candles)
        print("\n--- Technical Analysis Result ---")
        for key, value in result.items():
            print(f"{key}: {value}")
    else:
        print("Failed to fetch candles.")

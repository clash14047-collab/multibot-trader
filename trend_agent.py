import pandas as pd
import ta

class TrendAgent:
    def analyze(self, candles: list) -> dict:
        if len(candles) < 30:
            return {"signal": "WAIT", "reason": "Not enough data"}

        df = pd.DataFrame(candles)
        df['h'] = pd.to_numeric(df['h'])
        df['l'] = pd.to_numeric(df['l'])
        df['c'] = pd.to_numeric(df['c'])
        
        adx = ta.trend.ADXIndicator(high=df['h'], low=df['l'], close=df['c'], window=14).adx()
        atr = ta.volatility.AverageTrueRange(high=df['h'], low=df['l'], close=df['c'], window=14).average_true_range()
        ema20 = ta.trend.EMAIndicator(df['c'], window=20).ema_indicator()
        ema50 = ta.trend.EMAIndicator(df['c'], window=50).ema_indicator()

        last_adx = adx.iloc[-1]
        last_atr = atr.iloc[-1]
        last_ema20 = ema20.iloc[-1]
        last_ema50 = ema50.iloc[-1]
        last_close = float(df['c'].iloc[-1])

        signal = "WAIT"
        reason = "Weak trend or ranging market"

        if last_adx > 25:
            if last_ema20 > last_ema50 and last_close > last_ema20:
                signal = "LONG"
                reason = f"Strong uptrend (ADX {last_adx:.1f}) and price above EMAs"
            elif last_ema20 < last_ema50 and last_close < last_ema20:
                signal = "SHORT"
                reason = f"Strong downtrend (ADX {last_adx:.1f}) and price below EMAs"

        return {
            "signal": signal,
            "reason": reason,
            "adx": round(last_adx, 2),
            "atr": round(last_atr, 2)
        }

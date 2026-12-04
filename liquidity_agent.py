import pandas as pd

class LiquidityAgent:
    def analyze(self, candles: list) -> dict:
        if len(candles) < 20:
            return {"signal": "WAIT", "reason": "Not enough data"}
        
        df = pd.DataFrame(candles)
        df['h'] = pd.to_numeric(df['h'])
        df['l'] = pd.to_numeric(df['l'])
        df['c'] = pd.to_numeric(df['c'])
        df['o'] = pd.to_numeric(df['o'])
        
        last_close = df['c'].iloc[-1]
        prev_high = df['h'].iloc[-2]
        prev_low = df['l'].iloc[-2]
        
        if last_close < prev_low * 0.999 and df['c'].iloc[-1] > df['o'].iloc[-1]:
            return {"signal": "LONG", "reason": "Liquidity sweep below low, bullish rejection"}
        elif last_close > prev_high * 1.001 and df['c'].iloc[-1] < df['o'].iloc[-1]:
            return {"signal": "SHORT", "reason": "Liquidity sweep above high, bearish rejection"}
            
        return {"signal": "WAIT", "reason": "No clear liquidity sweep"}

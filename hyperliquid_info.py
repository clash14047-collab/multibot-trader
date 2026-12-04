import time
from hyperliquid.info import Info
from hyperliquid.utils import constants

class HyperliquidInfo:
    def __init__(self, testnet: bool = True):
        base_url = constants.TESTNET_API_URL if testnet else constants.MAINNET_API_URL
        self.info = Info(base_url, skip_ws=True)
        self.testnet = testnet

    def get_mid_price(self, coin: str) -> float:
        mids = self.info.all_mids()
        if coin not in mids:
            raise ValueError(f"Symbol {coin} not found")
        return float(mids[coin])

    def get_candles(self, coin: str, interval: str = "5m", lookback_hours: int = 1) -> list:
        end_ms = int(time.time() * 1000)
        start_ms = end_ms - (lookback_hours * 3600 * 1000)
        return self.info.candles_snapshot(
            name=coin,
            interval=interval,
            startTime=start_ms,
            endTime=end_ms
        )

if __name__ == "__main__":
    print("Connecting to Hyperliquid Testnet...")
    hl = HyperliquidInfo(testnet=True)
    
    try:
        print("BTC Mid Price:", hl.get_mid_price("BTC"))
        candles = hl.get_candles("BTC", interval="5m", lookback_hours=1)
        print(f"Fetched {len(candles)} candles (5m timeframe).")
        if candles:
            print("Latest candle:", candles[-1])
    except Exception as e:
        print("Error:", e)

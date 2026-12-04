import time
from hyperliquid_info import HyperliquidInfo
from president_agent import PresidentAgent
from risk_agent import RiskAgent

def run_orchestrator():
    print("==== STARTING MULTI-AGENT ORCHESTRATOR ====")
    hl = HyperliquidInfo(testnet=True)
    president = PresidentAgent()
    risk = RiskAgent()
    
    balance = 1000.0
    symbol = "BTC"

    try:
        while True:
            print(f"\n[--- Fetching data for {symbol} ---]")
            candles = hl.get_candles(symbol, interval="5m", lookback_hours=10)
            
            if len(candles) > 50:
                decision = president.decide(candles)
                signal = decision['final_signal']
                price = float(candles[-1]['c'])
                
                print(f"Signal: |{signal}| Price: {price}")
                
                if signal in ["LONG", "SHORT"]:
                    risk_result = risk.calculate_position(balance, price)
                    print(f"Risk Agent: Size: {risk_result['position_size']}, Risk: ${risk_result['risk_amount']}")
                
                print("Waiting 10 seconds for next iteration...")
                time.sleep(10)
            else:
                print("Not enough candles. Retrying...")
                time.sleep(10)
    except KeyboardInterrupt:
        print("\nStopping Orchestrator...")

if __name__ == "__main__":
    run_orchestrator()
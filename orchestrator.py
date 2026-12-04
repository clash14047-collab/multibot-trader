import time
from hyperliquid_info import HyperliquidInfo
from president_agent import PresidentAgent
from risk_agent import RiskAgent
from executor import PaperExecutor

def run_orchestrator():
    print("==== STARTING MULTI-AGENT ORCHESTRATOR ====")
    hl = HyperliquidInfo(testnet=True)
    president = PresidentAgent()
    risk = RiskAgent()
    executor = PaperExecutor()
    
    symbol = "BTC"

    try:
        while True:
            candles = hl.get_candles(symbol, interval="5m", lookback_hours=10)
            
            if len(candles) > 50:
                decision = president.decide(candles)
                signal = decision['final_signal']
                price = float(candles[-1]['c'])
                
                executor.check_exit(price, signal)
                
                if signal in ["LONG", "SHORT"]:
                    risk_result = risk.calculate_position(executor.balance, price)
                    executor.execute(signal, price, risk_result['position_size'])
                
                votes = ""
                if "tech" in decision:
                    votes = f"[tech: {decision['tech']}, vol: {decision['vol']}, trend: {decision['trend']}, liq: {decision['liq']}] | "
                
                print(f"{votes}Signal: {signal} | Price: {price} | PNL: ${executor.update_pnl(price)} | Balance: ${round(executor.balance, 2)}")
                time.sleep(10)
            else:
                time.sleep(10)
    except KeyboardInterrupt:
        print("\nStopping Orchestrator...")

if __name__ == "__main__":
    run_orchestrator()
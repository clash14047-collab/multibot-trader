class SkepticAgent:
    def analyze(self, tech_res, vol_res, trend_res):
        tech_sig = tech_res['signal']
        vol_sig = vol_res['signal']
        trend_sig = trend_res['signal']
        
        if tech_sig != "WAIT" and trend_sig != "WAIT" and tech_sig != trend_sig:
            return {"status": "VETO", "reason": "Conflict between Technical and Trend"}
            
        if vol_sig == "WAIT" and trend_sig == "WAIT":
            return {"status": "WARNING", "reason": "Lack of momentum and volume"}
            
        return {"status": "PASS", "reason": "No major conflict detected"}

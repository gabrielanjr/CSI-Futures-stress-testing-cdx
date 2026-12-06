from datetime import date

def tau(valuation, expiry):
    d=(date.fromisoformat(expiry)-date.fromisoformat(valuation)).days
    if d<=0: raise ValueError("Contract expired or expires on valuation date")
    return d/365.0

def model_future(spot, borrow, t): return spot*(1-borrow*t)

def leg_pnl(direction, lots, multiplier, stressed, base): return direction*lots*multiplier*(stressed-base)


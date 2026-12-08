from datetime import date

def tau(valuation, expiry):
    d=(date.fromisoformat(expiry)-date.fromisoformat(valuation)).days
    if d<=0: raise ValueError("Contract expired or expires on valuation date")
    return d/365.0

def model_future(spot, borrow, t): return spot*(1-borrow*t)

def leg_pnl(direction, lots, multiplier, stressed, base): return direction*lots*multiplier*(stressed-base)

def borrow_exposure_usd_per_bp(market_value_usd, days_to_maturity):
    """Negative IR-BPV proxy: USD P&L for a +1 bp move in annualized borrow."""
    return -market_value_usd * days_to_maturity / 365.0 / 10000.0

def absolute_basis_to_borrow_bp(basis_points, spot, days_to_maturity):
    """Map a futures-minus-spot basis point shock to equivalent borrow bp.

    Positive basis_points means futures basis widens (F-S increases), which
    implies a decrease in borrow under F=S*(1-borrow*tau).
    """
    if spot <= 0 or days_to_maturity <= 0:
        raise ValueError("spot and days_to_maturity must be positive")
    tau = days_to_maturity / 365.0
    return -basis_points / (spot * tau) * 10000.0

def borrow_pnl_usd(exposure_usd_per_bp, borrow_move_bp):
    return exposure_usd_per_bp * borrow_move_bp


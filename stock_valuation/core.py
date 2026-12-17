"""DCF and multiple-based intrinsic value for stock-valuation."""

def dcf_value(fcf, growth, years, discount, terminal, shares):
    if discount <= terminal:
        raise ValueError("discount rate must exceed terminal growth")
    pv = 0.0
    cash = fcf
    for t in range(1, years + 1):
        cash = cash * (1 + growth)
        pv += cash / (1 + discount) ** t
    tv = cash * (1 + terminal) / (discount - terminal)
    pv += tv / (1 + discount) ** years
    per_share = pv / shares if shares else 0.0
    return {"enterprise_value": round(pv, 2), "per_share": round(per_share, 2), "equity_value": round(pv, 2)}

def margin_of_safety(price, intrinsic):
    return round((intrinsic - price) / intrinsic * 100.0, 1) if intrinsic else 0.0

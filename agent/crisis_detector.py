def simulate_crisis(supplier, crisis_type):

    supplier = supplier.copy()

    if crisis_type == "Supplier Shutdown":
        supplier["status"] = "Disrupted"
        supplier["available_stock"] = 0
        risk_score = 100

    elif crisis_type == "Delivery Delay":
        supplier["delivery_days"] += 5
        risk_score = 75

    elif crisis_type == "Price Increase":
        supplier["price"] *= 1.30
        risk_score = 60

    elif crisis_type == "Stock Reduction":
        supplier["available_stock"] *= 0.30
        risk_score = 70

    else:
        raise ValueError("Unknown crisis type")

    if risk_score >= 80:
        severity = "Critical"
    elif risk_score >= 60:
        severity = "High"
    elif risk_score >= 40:
        severity = "Medium"
    else:
        severity = "Low"

    return {
        "supplier": supplier,
        "crisis_type": crisis_type,
        "risk_score": risk_score,
        "severity": severity
    }
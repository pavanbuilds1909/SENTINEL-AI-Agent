import pandas as pd


def simulate_disruption(suppliers, supplier_id, disruption_type):
    """
    Simulates a disruption affecting a selected supplier.
    """

    suppliers = suppliers.copy()

    supplier_index = suppliers[
        suppliers["supplier_id"] == supplier_id
    ].index

    if len(supplier_index) == 0:
        return suppliers, "Supplier not found."

    index = supplier_index[0]
    supplier_name = suppliers.loc[index, "supplier_name"]

    if disruption_type == "Supplier Shutdown":
        suppliers.loc[index, "status"] = "Disrupted"
        message = f"{supplier_name} has been shut down."

    elif disruption_type == "Delivery Delay":
        suppliers.loc[index, "delivery_days"] += 5
        message = f"{supplier_name} is experiencing a 5-day delivery delay."

    elif disruption_type == "Price Increase":
        suppliers.loc[index, "price"] *= 1.25
        message = f"{supplier_name} has increased its price by 25%."

    elif disruption_type == "Stock Reduction":
        suppliers.loc[index, "available_stock"] *= 0.5
        message = f"{supplier_name} has lost 50% of its available stock."

    else:
        message = "Unknown disruption type."

    return suppliers, message


def find_best_alternative(suppliers, supplier_id):
    """
    Finds and ranks alternative suppliers for the affected product.
    """

    affected = suppliers[
        suppliers["supplier_id"] == supplier_id
    ]

    if affected.empty:
        return pd.DataFrame(), None

    product = affected.iloc[0]["product"]

    alternatives = suppliers[
        (suppliers["product"] == product) &
        (suppliers["supplier_id"] != supplier_id) &
        (suppliers["status"] == "Active") &
        (suppliers["available_stock"] > 0)
    ].copy()

    if alternatives.empty:
        return alternatives, None

    # Calculate a score based on price, delivery speed and reliability.
    alternatives["price_score"] = (
        alternatives["price"].min() / alternatives["price"]
    )

    alternatives["delivery_score"] = (
        alternatives["delivery_days"].min() /
        alternatives["delivery_days"]
    )

    alternatives["reliability_score"] = (
        alternatives["reliability"] / 100
    )

    alternatives["agent_score"] = (
        alternatives["price_score"] * 0.4 +
        alternatives["delivery_score"] * 0.3 +
        alternatives["reliability_score"] * 0.3
    ) * 100

    alternatives = alternatives.sort_values(
        by="agent_score",
        ascending=False
    )

    best_supplier = alternatives.iloc[0]

    return alternatives, best_supplier
def execute_recovery(suppliers, affected_supplier_id, alternative_supplier_id):
    """
    Executes recovery by reallocating the affected supplier's
    available supply to the selected alternative.
    """

    suppliers = suppliers.copy()

    affected = suppliers[
        suppliers["supplier_id"] == affected_supplier_id
    ]

    alternative = suppliers[
        suppliers["supplier_id"] == alternative_supplier_id
    ]

    if affected.empty or alternative.empty:
        return suppliers, "Supplier not found."

    affected_index = affected.index[0]
    alternative_index = alternative.index[0]

    if alternative.iloc[0]["status"] != "Active":
        return suppliers, "Alternative supplier is not active."

    if affected.iloc[0]["product"] != alternative.iloc[0]["product"]:
        return suppliers, "Product mismatch. Recovery cancelled."

    if affected.iloc[0]["status"] == "Disrupted":
        transferred_stock = min(
            affected.iloc[0]["available_stock"],
            alternative.iloc[0]["available_stock"]
        )

        if transferred_stock <= 0:
            return suppliers, "No stock available for recovery."

        suppliers.loc[alternative_index, "available_stock"] += transferred_stock
        suppliers.loc[affected_index, "available_stock"] -= transferred_stock

        message = (
            f"Recovery executed successfully. "
            f"{transferred_stock:.0f} units transferred to "
            f"{alternative.iloc[0]['supplier_name']}."
        )

        return suppliers, message

    return suppliers, "The affected supplier is not shut down."
def assess_crisis_severity(disruption_type):
    """
    Evaluates the severity of a supplier disruption.
    """

    severity_data = {
        "Supplier Shutdown": {
            "score": 100,
            "level": "Critical",
            "reason": "Supplier operations have completely stopped."
        },
        "Delivery Delay": {
            "score": 75,
            "level": "High",
            "reason": "Delayed deliveries may affect production schedules."
        },
        "Stock Reduction": {
            "score": 65,
            "level": "High",
            "reason": "Reduced supplier stock may affect supply availability."
        },
        "Price Increase": {
            "score": 40,
            "level": "Medium",
            "reason": "Increased procurement costs may affect the budget."
        }
    }

    return severity_data.get(
        disruption_type,
        {
            "score": 0,
            "level": "Low",
            "reason": "No major disruption detected."
        }
    )
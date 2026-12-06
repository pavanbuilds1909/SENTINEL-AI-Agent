import pandas as pd


def select_best_supplier(suppliers, affected_supplier_id, product):

    # Find alternative suppliers for the same product
    candidates = suppliers[
        (suppliers["product"] == product) &
        (suppliers["status"] == "Active") &
        (suppliers["supplier_id"] != affected_supplier_id)
    ].copy()

    # Check whether alternatives exist
    if candidates.empty:
        return None

    # Calculate supplier performance scores
    min_price = candidates["price"].min()
    min_delivery = candidates["delivery_days"].min()
    max_stock = candidates["available_stock"].max()

    candidates["price_score"] = (
        min_price / candidates["price"] * 100
    )

    candidates["delivery_score"] = (
        min_delivery / candidates["delivery_days"] * 100
    )

    candidates["reliability_score"] = candidates["reliability"]

    if max_stock > 0:
        candidates["stock_score"] = (
            candidates["available_stock"] / max_stock * 100
        )
    else:
        candidates["stock_score"] = 0

    # Calculate overall supplier score
    candidates["total_score"] = (
        candidates["price_score"] * 0.35 +
        candidates["delivery_score"] * 0.25 +
        candidates["reliability_score"] * 0.30 +
        candidates["stock_score"] * 0.10
    )

    # Select the highest-scoring supplier
    best_supplier = candidates.sort_values(
        by="total_score",
        ascending=False
    ).iloc[0]

    return best_supplier

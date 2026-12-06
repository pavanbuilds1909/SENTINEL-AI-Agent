from agent.crisis_detector import simulate_crisis
from agent.supplier_selector import select_best_supplier
from database.db_manager import save_crisis


def handle_crisis(suppliers, supplier_id, crisis_type):

    # Find the affected supplier
    affected = suppliers[
        suppliers["supplier_id"] == supplier_id
    ]

    if affected.empty:
        return {
            "success": False,
            "message": "Supplier not found."
        }

    affected_supplier = affected.iloc[0]

    # Detect and simulate the crisis
    crisis = simulate_crisis(
        affected_supplier,
        crisis_type
    )

    # Find the best alternative supplier
    alternative = select_best_supplier(
        suppliers,
        supplier_id,
        affected_supplier["product"]
    )

    if alternative is not None:
        alternative_name = alternative["supplier_name"]
        recovery_status = "Alternative Selected"
        success = True
    else:
        alternative_name = "No alternative available"
        recovery_status = "Recovery Failed"
        success = False

    # Save crisis information in SQLite
    save_crisis(
        supplier_id=supplier_id,
        crisis_type=crisis_type,
        severity=crisis["severity"],
        risk_score=crisis["risk_score"],
        alternative_supplier=alternative_name,
        recovery_status=recovery_status
    )

    return {
        "success": success,
        "supplier": affected_supplier["supplier_name"],
        "crisis_type": crisis_type,
        "severity": crisis["severity"],
        "risk_score": crisis["risk_score"],
        "alternative_supplier": alternative_name,
        "recovery_status": recovery_status
    }
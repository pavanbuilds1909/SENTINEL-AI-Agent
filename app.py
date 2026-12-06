import streamlit as st
import pandas as pd
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from database.db_manager import initialize_database, get_crisis_history
from agent.recovery_agent import handle_crisis

st.set_page_config(
    page_title="SENTINEL | AI Supply Chain Agent",
    page_icon="🛡️",
    layout="wide"
)

SUPPLIER_FILE = BASE_DIR / "data" / "suppliers.csv"
INVENTORY_FILE = BASE_DIR / "data" / "inventory.csv"

@st.cache_data
def load_suppliers():
    return pd.read_csv(SUPPLIER_FILE)

@st.cache_data
def load_inventory():
    return pd.read_csv(INVENTORY_FILE)

initialize_database()

st.title("🛡️ SENTINEL")
st.subheader("Autonomous Supply Chain Crisis Intelligence Agent")

st.markdown("---")

suppliers = load_suppliers()
inventory = load_inventory()

# Supply Chain Overview
st.header("📊 Supply Chain Overview")

total_suppliers = len(suppliers)
active_suppliers = len(
    suppliers[suppliers["status"] == "Active"]
)
disrupted_suppliers = total_suppliers - active_suppliers
total_inventory = inventory["current_stock"].sum()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Suppliers", total_suppliers)
col2.metric("Active Suppliers", active_suppliers)
col3.metric("Disrupted Suppliers", disrupted_suppliers)
col4.metric("Total Inventory", f"{total_inventory:,}")

st.markdown("---")

# Inventory
st.header("📦 Inventory Management")
st.dataframe(inventory, use_container_width=True, hide_index=True)

st.markdown("---")

# Supplier Management
st.header("🏭 Supplier Management")
st.dataframe(suppliers, use_container_width=True, hide_index=True)

st.markdown("---")

# Crisis Simulation
st.header("🚨 Crisis Simulation & Recovery")

st.write(
    "Simulate a supply chain disruption and allow SENTINEL "
    "to analyse the crisis and select an alternative supplier."
)

supplier_options = suppliers[
    suppliers["status"] == "Active"
]

selected_supplier = st.selectbox(
    "Select affected supplier",
    supplier_options["supplier_id"].tolist()
)

crisis_type = st.selectbox(
    "Select crisis type",
    [
        "Supplier Shutdown",
        "Delivery Delay",
        "Price Increase",
        "Stock Reduction"
    ]
)

if st.button("🚀 Activate SENTINEL Agent"):

    result = handle_crisis(
        suppliers,
        selected_supplier,
        crisis_type
    )

    st.session_state["last_result"] = result

    st.rerun()

# Display agent decision
if "last_result" in st.session_state:

    result = st.session_state["last_result"]

    st.subheader("🤖 SENTINEL Decision Report")

    if result["success"]:
        st.success("Alternative supplier successfully identified.")
    else:
        st.error("No suitable alternative supplier found.")

    col1, col2, col3 = st.columns(3)

    col1.metric("Risk Score", f'{result["risk_score"]}/100')
    col2.metric("Severity", result["severity"])
    col3.metric("Crisis", result["crisis_type"])

    st.write("**Affected Supplier:**", result["supplier"])

    st.write(
        "**Selected Alternative:**",
        result["alternative_supplier"]
    )

    st.write(
        "**Recovery Status:**",
        result["recovery_status"]
    )

st.markdown("---")

# Crisis History
st.header("📋 Crisis History")

history = get_crisis_history()

if not history.empty:
    st.dataframe(
        history,
        use_container_width=True,
        hide_index=True
    )
else:
    st.info("No supply chain crises have been recorded yet.")

st.markdown("---")

st.caption(
    "SENTINEL | Autonomous Supply Chain Crisis Intelligence System"
)
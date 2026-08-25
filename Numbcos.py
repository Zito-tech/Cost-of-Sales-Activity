import streamlit as st

st.set_page_config(
    page_title="Cost of Sales Example",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Cost of Sales — Inventory Example")

st.markdown(
    """
    This example demonstrates how **Opening Stock + Purchases − Closing Stock**
    determines the Cost of Sales for the period.
    """
)

# -----------------------------
# INPUTS
# -----------------------------
st.sidebar.header("Business Inputs")

purchase_value = st.sidebar.number_input(
    "Value of goods purchased",
    min_value=0.0,
    value=100.0,
    step=10.0
)

# Scenario 1: Nothing sold
closing_stock_1 = purchase_value
cost_of_sales_1 = purchase_value - closing_stock_1

# Scenario 2: Everything sold
closing_stock_2 = 0.0
cost_of_sales_2 = purchase_value - closing_stock_2


# -----------------------------
# THREE-COLUMN LAYOUT
# -----------------------------
left, middle, right = st.columns([1, 1.2, 1])


# =========================================================
# SCENARIO 1
# =========================================================
with left:

    st.subheader("Scenario 1")
    st.markdown("### 🏭 Nothing Sold")

    st.info(
        "The business purchased goods, but did not sell anything "
        "during the month."
    )

    st.metric(
        "Purchases",
        f"{purchase_value:,.2f}"
    )

    st.metric(
        "Closing Stock",
        f"{closing_stock_1:,.2f}"
    )

    st.markdown("---")

    st.markdown("**What happened?**")

    st.write(
        f"""
        The business purchased **{purchase_value:,.2f}** worth of goods.

        Nothing was sold, so the entire **{closing_stock_1:,.2f}**
        remains in the warehouse.
        """
    )

    st.success(
        f"Inventory remaining in warehouse: {closing_stock_1:,.2f}"
    )


# =========================================================
# MIDDLE — COST OF SALES
# =========================================================
with middle:

    st.subheader("🧮 Cost of Sales")

    st.markdown("### Scenario 1 — Nothing Sold")

    st.markdown(
        f"""
        **Opening Stock**

        0.00

        **+ Purchases**

        {purchase_value:,.2f}

        **− Closing Stock**

        {closing_stock_1:,.2f}
        """
    )

    st.markdown("---")

    st.markdown(
        f"""
        ### Cost of Sales

        # {cost_of_sales_1:,.2f}
        """
    )

    st.caption(
        "Cost of Sales = Opening Stock + Purchases − Closing Stock"
    )

    st.markdown("---")

    st.markdown("### Scenario 2 — Everything Sold")

    st.markdown(
        f"""
        **Opening Stock**

        0.00

        **+ Purchases**

        {purchase_value:,.2f}

        **− Closing Stock**

        {closing_stock_2:,.2f}
        """
    )

    st.markdown("---")

    st.markdown(
        f"""
        ### Cost of Sales

        # {cost_of_sales_2:,.2f}
        """
    )

    st.caption(
        "Because the goods were sold, there is no closing stock."
    )


# =========================================================
# SCENARIO 2
# =========================================================
with right:

    st.subheader("Scenario 2")
    st.markdown("### 🛒 Inventory Sold")

    st.info(
        "The business purchased goods and sold all of them "
        "during the month."
    )

    st.metric(
        "Purchases",
        f"{purchase_value:,.2f}"
    )

    st.metric(
        "Closing Stock",
        f"{closing_stock_2:,.2f}"
    )

    st.markdown("---")

    st.markdown("**What happened?**")

    st.write(
        f"""
        The business purchased **{purchase_value:,.2f}** worth of goods.

        The entire amount was sold during the month.

        Therefore, there is **0.00** worth of inventory remaining
        in the warehouse.
        """
    )

    st.success(
        f"Inventory remaining in warehouse: {closing_stock_2:,.2f}"
    )


# -----------------------------
# EXPLANATION
# -----------------------------
st.markdown("---")

st.header("💡 The Key Principle")

col1, col2 = st.columns(2)

with col1:
    st.markdown("### Scenario 1")
    st.write(
        "Nothing was sold, therefore the goods remain in inventory."
    )

    st.latex(
        r"0 + 100 - 100 = 0"
    )

    st.success("Cost of Sales = 0")


with col2:
    st.markdown("### Scenario 2")
    st.write(
        "Everything was sold, therefore there is no closing inventory."
    )

    st.latex(
        r"0 + 100 - 0 = 100"
    )

    st.success("Cost of Sales = 100")


import streamlit as st
import plotly.express as px
from main import analysis_results
from visualization import create_visualizations

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Coffee Haven Analytics",
    page_icon="☕",
    layout="wide"
)

st.title("☕ Coffee Haven Business Analytics")
st.write(
    "An interactive dashboard analysing sales performance, "
    "product profitability and customer loyalty."
)

# ==========================================
# CREATE VISUALIZATIONS
# ==========================================

charts = create_visualizations(analysis_results)

# ==========================================
# DASHBOARD 1: SALES PERFORMANCE
# ==========================================

st.header("1. Sales Performance Dashboard")

col1, col2 = st.columns(2)

with col1:
    st.plotly_chart(
        charts["in_store_products"],
        use_container_width=True
    )

with col2:
    st.plotly_chart(
        charts["online_products"],
        use_container_width=True
    )

col3, col4 = st.columns(2)

with col3:
    st.plotly_chart(
        charts["store_performance"],
        use_container_width=True
    )

with col4:
    st.plotly_chart(
        charts["daily_sales"],
        use_container_width=True
    )

# ==========================================
# DASHBOARD 2: CUSTOMER BEHAVIOUR
# ==========================================

st.header("2. Customer Behaviour and Loyalty Dashboard")

col5, col6 = st.columns(2)

with col5:
    st.plotly_chart(
        charts["loyalty_comparison"],
        use_container_width=True
    )

with col6:
    st.plotly_chart(
        charts["loyalty_points"],
        use_container_width=True
    )

# ==========================================
# FOOTNOTE
# ==========================================

st.divider()

st.caption(
    "Note: Online sales and profit figures are estimates based "
    "on product list prices. In-store profit is calculated before "
    "discounts. Store performance represents transaction records, "
    "not confirmed unique transactions."
)
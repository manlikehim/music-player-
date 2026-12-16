
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd

def create_visualizations(analysis_results):

    # ==========================================
    # 1. IN-STORE PRODUCT PROFITABILITY
    # ==========================================

    products = analysis_results["product_performance"]

    top_products = products.nlargest(10, "gross_profit")

    fig1 = px.bar(
        top_products,
        x="product_name",
        y="gross_profit",
        color="category",
        title="Top 10 Most Profitable In-Store Products",
        labels={
            "product_name": "Product",
            "gross_profit": "Gross Profit"
        }
    )

    fig1.update_layout(
        xaxis_tickangle=-35,
        template="plotly_white"
    )

    # ==========================================
    # 2. ONLINE PRODUCT PERFORMANCE
    # ==========================================

    online_products = analysis_results["online_products"]

    top_online = online_products.nlargest(10, "estimated_profit")

    fig2 = px.bar(
        top_online,
        x="product_name",
        y="estimated_profit",
        color="category",
        title="Top 10 Online Products by Estimated Profit",
        labels={
            "product_name": "Product",
            "estimated_profit": "Estimated Profit"
        }
    )

    fig2.update_layout(
        xaxis_tickangle=-35,
        template="plotly_white"
    )

    # ==========================================
    # 3. STORE PERFORMANCE
    # ==========================================

    stores = analysis_results["store_performance"]

    fig3 = px.bar(
        stores,
        x="store_id",
        y="transaction_records",
        color="transaction_records",
        title="Transaction Records by Store",
        labels={
            "store_id": "Store",
            "transaction_records": "Transaction Records"
        }
    )

    fig3.update_layout(template="plotly_white")

    # ==========================================
    # 4. SALES ACTIVITY OVER TIME
    # ==========================================

    in_store = analysis_results["in_store_daily"].copy()
    online = analysis_results["online_daily"].copy()

    in_store = in_store.rename(
        columns={"transaction_date": "date"}
    )

    online = online.rename(
        columns={"order_date": "date"}
    )

    in_store["channel"] = "In-store"
    online["channel"] = "Online"

    in_store = in_store.rename(
        columns={"in_store_transactions": "orders"}
    )

    online = online.rename(
        columns={"online_orders": "orders"}
    )

    daily_sales = pd.concat(
        [in_store[["date", "channel", "orders"]],
         online[["date", "channel", "orders"]]],
        ignore_index=True
    )

    fig4 = px.line(
        daily_sales,
        x="date",
        y="orders",
        color="channel",
        markers=True,
        title="Daily Sales Activity by Channel",
        labels={
            "date": "Date",
            "orders": "Number of Transactions / Orders",
            "channel": "Sales Channel"
        }
    )

    fig4.update_layout(template="plotly_white")

    # ==========================================
    # 5. LOYALTY VS NON-LOYALTY CUSTOMERS
    # ==========================================

    loyalty = analysis_results["loyalty_comparison"]

    fig5 = px.bar(
        loyalty,
        x="customer_type",
        y="average_estimated_spend",
        color="customer_type",
        title="Average Estimated Online Spend: Loyalty vs Non-Loyalty",
        labels={
            "customer_type": "Customer Type",
            "average_estimated_spend": "Average Estimated Spend"
        }
    )

    fig5.update_layout(template="plotly_white")

    # ==========================================
    # 6. LOYALTY POINTS ACTIVITY
    # ==========================================

    points = analysis_results["points_summary"]

    fig6 = px.bar(
        points,
        x="activity_type",
        y="total_points",
        color="activity_type",
        title="Loyalty Points by Activity Type",
        labels={
            "activity_type": "Activity Type",
            "total_points": "Total Points"
        }
    )

    fig6.update_layout(template="plotly_white")

    return {
        "in_store_products": fig1,
        "online_products": fig2,
        "store_performance": fig3,
        "daily_sales": fig4,
        "loyalty_comparison": fig5,
        "loyalty_points": fig6
    }
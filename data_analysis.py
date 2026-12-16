import pandas as pd


def analyse_datasets(transformed_data, transactions_header, loyalty_activity):

    in_store = transformed_data["in_store_sales"].copy()
    online = transformed_data["online_sales"].copy()
    header = transactions_header.copy()
    loyalty = loyalty_activity.copy()

    # ==========================================
    # 1. IN-STORE PRODUCT PROFITABILITY
    # ==========================================

    product_performance = in_store.groupby(
        ["product_id", "product_name", "category"],
        as_index=False
    ).agg(
        units_sold=("quantity", "sum"),
        gross_sales=("gross_sales", "sum"),
        total_cost=("total_cost", "sum"),
        gross_profit=("gross_profit_before_discount", "sum")
    )

    product_performance = product_performance.sort_values(
        "gross_profit", ascending=False
    )

    print("\n========== PRODUCT PROFITABILITY ==========")

    print("\nTOP 5 MOST PROFITABLE PRODUCTS")
    print(product_performance.head(5).to_string(index=False))

    print("\nBOTTOM 5 LEAST PROFITABLE PRODUCTS")
    print(product_performance.tail(5).sort_values(
        "gross_profit"
    ).to_string(index=False))

    # ==========================================
    # 2. ONLINE PRODUCT PERFORMANCE
    # ==========================================

    online_products = online.groupby(
        ["product_id", "product_name", "category"],
        as_index=False
    ).agg(
        orders=("online_order_id", "count"),
        estimated_sales=("estimated_sales", "sum"),
        estimated_profit=("estimated_profit_before_discount", "sum")
    )

    online_products = online_products.sort_values(
        "estimated_profit", ascending=False
    )

    print("\n========== ONLINE PRODUCT PERFORMANCE ==========")
    print("\nTOP 5 ONLINE PRODUCTS")
    print(online_products.head(5).to_string(index=False))

    # ==========================================
    # 3. STORE PERFORMANCE
    # ==========================================

    store_performance = header.groupby(
        "store_id",
        as_index=False
    ).agg(
        transaction_records=("pos_receipt_id", "count"),
        loyalty_transactions=("loyalty_member_id", "count")
    )

    store_performance["non_loyalty_transactions"] = (
        store_performance["transaction_records"]
        - store_performance["loyalty_transactions"]
    )

    store_performance = store_performance.sort_values(
        "transaction_records", ascending=False
    )

    print("\n========== STORE PERFORMANCE ==========")
    print(store_performance.to_string(index=False))

    # ==========================================
    # 4. SALES BY TIME
    # ==========================================

    header["transaction_date"] = header["trans_datetime"].dt.date
    online["order_date"] = online["order_datetime"].dt.date

    in_store_daily = header.groupby(
        "transaction_date"
    ).size().reset_index(name="in_store_transactions")

    online_daily = online.groupby(
        "order_date"
    ).size().reset_index(name="online_orders")

    print("\n========== DAILY SALES ACTIVITY ==========")

    print("\nIN-STORE TRANSACTIONS BY DATE")
    print(in_store_daily.head(10).to_string(index=False))

    print("\nONLINE ORDERS BY DATE")
    print(online_daily.head(10).to_string(index=False))

    # ==========================================
    # 5. LOYALTY VS NON-LOYALTY ONLINE CUSTOMERS
    # ==========================================

    online["customer_type"] = online["loyalty_member_id"].apply(
        lambda x: "Loyalty" if not pd.isna(x) else "Non-loyalty"
    )

    loyalty_comparison = online.groupby(
        "customer_type",
        as_index=False
    ).agg(
        orders=("online_order_id", "count"),
        estimated_spend=("estimated_sales", "sum"),
        estimated_profit=("estimated_profit_before_discount", "sum")
    )

    loyalty_comparison["average_estimated_spend"] = (
        loyalty_comparison["estimated_spend"]
        / loyalty_comparison["orders"]
    )

    print("\n========== LOYALTY CUSTOMER COMPARISON ==========")
    print(loyalty_comparison.to_string(index=False))

    # ==========================================
    # 6. IN-STORE LOYALTY ACTIVITY
    # ==========================================

    header["customer_type"] = header["loyalty_member_id"].apply(
        lambda x: "Loyalty" if not pd.isna(x) else "Non-loyalty"
    )

    in_store_loyalty = header.groupby(
        "customer_type"
    ).size().reset_index(name="transaction_records")

    print("\n========== IN-STORE LOYALTY COMPARISON ==========")
    print(in_store_loyalty.to_string(index=False))

    # ==========================================
    # 7. LOYALTY POINTS ACTIVITY
    # ==========================================

    points_summary = loyalty.groupby(
        "activity_type",
        as_index=False
    ).agg(
        activity_count=("points_txn_id", "count"),
        total_points=("points", "sum")
    )

    print("\n========== LOYALTY POINTS ACTIVITY ==========")
    print(points_summary.to_string(index=False))

    return {
        "product_performance": product_performance,
        "online_products": online_products,
        "store_performance": store_performance,
        "in_store_daily": in_store_daily,
        "online_daily": online_daily,
        "loyalty_comparison": loyalty_comparison,
        "in_store_loyalty": in_store_loyalty,
        "points_summary": points_summary
    }

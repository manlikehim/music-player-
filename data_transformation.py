def transform_datasets(integrated_data):

    # Retrieve integrated datasets
    in_store = integrated_data["in_store_sales"].copy()
    online = integrated_data["online_sales"].copy()

    # ==========================================
    # 1. TRANSFORM IN-STORE SALES
    # ==========================================

    # Calculate sales value before discounts
    in_store["gross_sales"] = (
        in_store["quantity"] * in_store["unit_price"]
    )

    # Calculate total product cost
    in_store["total_cost"] = (
        in_store["quantity"] * in_store["unit_cost"]
    )

    # Calculate gross profit before discounts
    in_store["gross_profit_before_discount"] = (
        in_store["gross_sales"] - in_store["total_cost"]
    )

    # ==========================================
    # 2. TRANSFORM ONLINE SALES
    # ==========================================

    # Online orders contain one product ID per row,
    # but do not contain quantity or actual unit price.
    # Use list price as an estimated product value.

    online["estimated_sales"] = online["list_price"]

    # Calculate estimated product cost
    online["estimated_cost"] = online["unit_cost"]

    # Calculate estimated profit before order discount
    online["estimated_profit_before_discount"] = (
        online["estimated_sales"] - online["estimated_cost"]
    )

    # ==========================================
    # 3. DISPLAY TRANSFORMATION RESULTS
    # ==========================================

    print("\n========== DATA TRANSFORMATION RESULTS ==========")

    print("\nIN-STORE SALES")
    print("Total gross sales:",
          round(in_store["gross_sales"].sum(), 2))

    print("Total product cost:",
          round(in_store["total_cost"].sum(), 2))

    print("Gross profit before discounts:",
          round(in_store["gross_profit_before_discount"].sum(), 2))

    print("\nONLINE SALES")
    print("Estimated product sales:",
          round(online["estimated_sales"].sum(), 2))

    print("Estimated product cost:",
          round(online["estimated_cost"].sum(), 2))

    print("Estimated profit before order discounts:",
          round(online["estimated_profit_before_discount"].sum(), 2))

    return {
        "in_store_sales": in_store,
        "online_sales": online
    }

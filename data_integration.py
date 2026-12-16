
def integrate_datasets(datasets):

    # Retrieve cleaned datasets
    header = datasets["transactions_header"].copy()
    line = datasets["transactions_line"].copy()
    products = datasets["products"].copy()
    orders = datasets["online_orders"].copy()
    customers = datasets["online_customers"].copy()

    # Remove suspicious receipt ID column from products
    product_lookup = products.drop(
        columns=["pos_receipt_id"],
        errors="ignore"
    )

    # ==========================================
    # 1. PREPARE IN-STORE SALES
    # ==========================================

    # Join transaction lines with product information
    in_store_sales = line.merge(
        product_lookup,
        on="product_id",
        how="left",
        validate="many_to_one"
    )

    # Keep transaction headers separate because
    # receipt IDs are repeated and cannot reliably
    # identify individual transactions.

    # ==========================================
    # 2. PREPARE ONLINE SALES
    # ==========================================

    online_sales = orders.merge(
        customers[
            ["online_customer_id", "city", "loyalty_member_id"]
        ],
        on="online_customer_id",
        how="left",
        validate="many_to_one"
    )

    # Add product information
    online_sales = online_sales.merge(
        product_lookup,
        on="product_id",
        how="left",
        validate="many_to_one"
    )

    # ==========================================
    # 3. DISPLAY INTEGRATION RESULTS
    # ==========================================

    print("\n========== DATA INTEGRATION RESULTS ==========")

    print("\nIN-STORE SALES")
    print("Dimensions:", in_store_sales.shape)

    print("\nTRANSACTION HEADERS")
    print("Dimensions:", header.shape)

    print("\nONLINE SALES")
    print("Dimensions:", online_sales.shape)

    return {
        "in_store_sales": in_store_sales,
        "transactions_header": header,
        "online_sales": online_sales
    }


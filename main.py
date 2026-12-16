
import pandas as pd
from data_cleaning import clean_datasets
from data_integration import integrate_datasets
from data_transformation import transform_datasets
from data_analysis import analyse_datasets

# ==========================================
# 1. LOAD ALL SEVEN DATASETS
# ==========================================

transactions_header = pd.read_csv("data/pos_transactions_header_1000_v2.csv")
products = pd.read_csv("data/pos_products_1000.csv")
loyalty_activity = pd.read_csv("data/loyalty_points_activity_2000.csv")
transactions_line = pd.read_csv("data/pos_transactions_line_2000.csv")
online_orders = pd.read_csv("data/online_orders_2000.csv")
loyalty_members = pd.read_csv("data/loyalty_members_2000.csv")
online_customers = pd.read_csv("data/online_customers_2000.csv")


# ==========================================
# 2. ORGANISE DATASETS INTO A DICTIONARY
# ==========================================

datasets = {
    "transactions_header": transactions_header,
    "products": products,
    "loyalty_activity": loyalty_activity,
    "transactions_line": transactions_line,
    "online_orders": online_orders,
    "loyalty_members": loyalty_members,
    "online_customers": online_customers
}


# ==========================================
# 3. INSPECT ORIGINAL DATASETS
# ==========================================

for name, df in datasets.items():

    print("\n" + "=" * 50)
    print("DATASET:", name)
    print("=" * 50)

    print("\nFirst 5 Records:")
    print(df.head())

    print("\nColumns:")
    print(df.columns.tolist())

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicate Records:")
    print(df.duplicated().sum())

    print("\nDataset Dimensions:")
    print(df.shape)


# ==========================================
# 4. CLEAN ALL DATASETS
# ==========================================

datasets = clean_datasets(datasets)


# ==========================================
# 5. DISPLAY CLEANING RESULTS
# ==========================================

for name, df in datasets.items():

    print(f"\n{name.upper()} AFTER CLEANING")
    print("Dimensions:", df.shape)

    print("Missing values:")
    print(df.isnull().sum())

    print("Data types:")
    print(df.dtypes)


# ==========================================
# 6. INTEGRATE DATASETS
# ==========================================

integrated_data = integrate_datasets(datasets)


# ==========================================
# 7. STORE INTEGRATED DATASETS
# ==========================================

in_store_sales = integrated_data["in_store_sales"]

transactions_header = integrated_data["transactions_header"]

online_sales = integrated_data["online_sales"]


# ==========================================
# 8. DISPLAY INTEGRATED DATA
# ==========================================

print("\nFIRST FIVE IN-STORE SALES RECORDS")
print(in_store_sales.head())

print("\nFIRST FIVE TRANSACTION HEADER RECORDS")
print(transactions_header.head())

print("\nFIRST FIVE ONLINE SALES RECORDS")
print(online_sales.head())

# ==========================================
# 9. TRANSFORM DATASETS
# ==========================================

transformed_data = transform_datasets(integrated_data)

in_store_sales = transformed_data["in_store_sales"]
online_sales = transformed_data["online_sales"]

# ==========================================
# 10. ANALYSE DATASETS
# ==========================================

analysis_results = analyse_datasets(
    transformed_data,
    transactions_header,
    datasets["loyalty_activity"]
)
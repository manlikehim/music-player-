import pandas as pd

def clean_datasets(datasets):

    # Work with copies so that the original datasets remain unchanged
    cleaned = {}

    for name, df in datasets.items():
        cleaned[name] = df.copy()

    # 1. Remove completely empty columns
    for name, df in cleaned.items():
        empty_columns = df.columns[df.isnull().all()].tolist()

        if empty_columns:
            df.drop(columns=empty_columns, inplace=True)
            print(f"{name}: Removed empty columns {empty_columns}")

    # 2. Remove unnecessary unnamed columns
    for name, df in cleaned.items():
        unnamed_columns = [
            col for col in df.columns
            if col.startswith("Unnamed:")
        ]

        if unnamed_columns:
            df.drop(columns=unnamed_columns, inplace=True)
            print(f"{name}: Removed unnamed columns {unnamed_columns}")

    # 3. Convert date columns into datetime format
    date_columns = {
        "transactions_header": ["trans_datetime"],
        "loyalty_activity": ["activity_datetime"],
        "online_orders": ["order_datetime"],
        "loyalty_members": ["enrolment_date", "date_of_birth"]
    }

    for dataset_name, columns in date_columns.items():
        for column in columns:
            cleaned[dataset_name][column] = pd.to_datetime(
                cleaned[dataset_name][column],
                dayfirst=True,
                errors="coerce"
            )

    # 4. Convert ID columns containing missing values
    id_columns = {
        "transactions_header": ["loyalty_member_id"],
        "online_orders": ["store_id"],
        "online_customers": ["loyalty_member_id"]
    }

    for dataset_name, columns in id_columns.items():
        for column in columns:
            cleaned[dataset_name][column] = (
                cleaned[dataset_name][column].astype("Int64")
            )

    # 5. Remove unnecessary spaces from text columns
    for name, df in cleaned.items():
        for column in df.select_dtypes(include=["object"]).columns:
            df[column] = df[column].str.strip()

    return cleaned
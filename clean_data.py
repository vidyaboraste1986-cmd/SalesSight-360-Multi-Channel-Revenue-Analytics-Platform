
import pandas as pd
from pathlib import Path

# Folder where this Python file is saved
folder = Path(__file__).resolve().parent

# Load datasets
crm = pd.read_csv(folder / "crm.csv")
orders = pd.read_csv(folder / "orders.csv")
payments = pd.read_csv(folder / "payments.csv")

datasets = {
    "CRM": crm,
    "Orders": orders,
    "Payments": payments
}

# Inspect the data
for name, df in datasets.items():
    print(f"\n{'=' * 40}")
    print(f"{name} DATA")
    print("=" * 40)

    print("Rows and columns:", df.shape)

    print("\nMissing values:")
    print(df.isnull().sum())

    print("\nDuplicate rows:", df.duplicated().sum())

# Remove exact duplicate rows
crm = crm.drop_duplicates()
orders = orders.drop_duplicates()
payments = payments.drop_duplicates()

# Remove duplicate records by unique IDs
crm = crm.drop_duplicates(subset=["lead_id"])
orders = orders.drop_duplicates(subset=["order_id"])
payments = payments.drop_duplicates(subset=["payment_id"])

# Convert date columns
crm["lead_date"] = pd.to_datetime(
    crm["lead_date"], errors="coerce"
)

orders["order_date"] = pd.to_datetime(
    orders["order_date"], errors="coerce"
)

# Convert numeric columns
crm["deal_value"] = pd.to_numeric(
    crm["deal_value"], errors="coerce"
)

orders["order_amount"] = pd.to_numeric(
    orders["order_amount"], errors="coerce"
)

payments["payment_amount"] = pd.to_numeric(
    payments["payment_amount"], errors="coerce"
)

# Save cleaned copies
crm.to_csv(folder / "cleaned_crm.csv", index=False)
orders.to_csv(folder / "cleaned_orders.csv", index=False)
payments.to_csv(folder / "cleaned_payments.csv", index=False)

print("\nData cleaning completed!")
print("Cleaned CSV files saved successfully.")

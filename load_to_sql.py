
import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine, text

# Find the folder containing this script
folder = Path(__file__).resolve().parent

# Create the SQLite database
db_path = folder / "salessight360.db"
engine = create_engine(
    f"sqlite:///{db_path.as_posix()}"
)

# CSV files and SQL table names
files = {
    "crm": "cleaned_crm.csv",
    "orders": "cleaned_orders.csv",
    "payments": "cleaned_payments.csv"
}

# Load CSV files into the database
for table_name, file_name in files.items():
    file_path = folder / file_name

    if not file_path.exists():
        raise FileNotFoundError(
            f"Missing file: {file_path}"
        )

    df = pd.read_csv(file_path)

    df.to_sql(
        table_name,
        engine,
        if_exists="replace",
        index=False
    )

    print(
        f"Loaded {len(df)} rows into {table_name}"
    )

# Verify the database tables
with engine.connect() as connection:
    for table_name in files:
        count = connection.execute(
            text(f"SELECT COUNT(*) FROM {table_name}")
        ).scalar_one()

        print(f"{table_name}: {count} rows")

print("\nSalesSight 360 SQL setup completed!")
print("Database saved at:", db_path)

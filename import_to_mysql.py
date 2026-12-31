
import pandas as pd
from sqlalchemy import create_engine

# MySQL connection settings for MAMP
DB_USER = "root"
DB_PASSWORD = "root"
DB_HOST = "127.0.0.1"
DB_PORT = 3306
DB_NAME = "salessight360"

# Create database connection
engine = create_engine(
    f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}"
    f"@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

# CSV files and their destination tables
files = {
    "crm": "cleaned_crm.csv",
    "orders": "cleaned_orders.csv",
    "payments": "cleaned_payments.csv"
}

try:
    with engine.connect() as connection:
        print("MySQL connection successful!")

    for table, filename in files.items():
        print(f"\nReading {filename}...")

        # Read the CSV, using its first row as column headers
        df = pd.read_csv(filename)

        print(f"Rows found: {len(df)}")

        # Import data in batches
        df.to_sql(
            name=table,
            con=engine,
            if_exists="replace",
            index=False,
            chunksize=250
        )

        print(f"Imported {len(df)} rows into {table}")

    print("\nAll datasets imported successfully!")

except Exception as error:
    print("\nError occurred:")
    print(repr(error))

finally:
    engine.dispose()


import pandas as pd
from sqlalchemy import create_engine
import matplotlib.pyplot as plt

# MAMP MySQL settings
DB_USER = "root"
DB_PASSWORD = "root"
DB_HOST = "127.0.0.1"
DB_PORT = 3306
DB_NAME = "salessight360"
# Connect to MySQL
connection_url = (
    f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}"
    f"@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

engine = create_engine(connection_url)

try:
    with engine.connect() as connection:
        print("MySQL connection successful!")

    orders = pd.read_sql("SELECT * FROM orders", engine)
    crm = pd.read_sql("SELECT * FROM crm", engine)
    payments = pd.read_sql("SELECT * FROM payments", engine)

    print("\n--- Dataset Counts ---")
    print("Orders:", len(orders))
    print("CRM Leads:", len(crm))
    print("Payment Records:", len(payments))

    # Key performance indicators
    total_revenue = orders["order_amount"].sum()
    total_orders = len(orders)
    average_order_value = orders["order_amount"].mean()
    conversion_rate = crm["deal_status"].eq("Won").mean() * 100

    print("\n--- SalesSight 360 KPIs ---")
    print(f"Total Revenue: {total_revenue:,.2f}")
    print(f"Total Orders: {total_orders:,}")
    print(f"Average Order Value: {average_order_value:,.2f}")
    print(f"Lead Conversion Rate: {conversion_rate:.2f}%")

    # Chart 1: Revenue by region
    revenue_by_region = (
        orders.groupby("region")["order_amount"]
        .sum()
        .sort_values(ascending=False)
    )

    revenue_by_region.plot(kind="bar", figsize=(9, 5))
    plt.title("Revenue by Region")
    plt.xlabel("Region")
    plt.ylabel("Revenue")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig("revenue_by_region.png", dpi=150)
    plt.show()

    # Chart 2: Monthly revenue
    orders["order_date"] = pd.to_datetime(orders["order_date"])

    monthly_revenue = (
        orders.assign(
            sales_month=orders["order_date"].dt.to_period("M").astype(str)
        )
        .groupby("sales_month")["order_amount"]
        .sum()
    )

    monthly_revenue.plot(
        kind="line", marker="o", figsize=(11, 5)
    )
    plt.title("Monthly Revenue Trend")
    plt.xlabel("Month")
    plt.ylabel("Revenue")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("monthly_revenue.png", dpi=150)
    plt.show()

    print("\nCharts saved successfully!")

except Exception as error:
    print("\nSomething went wrong:")
    print(error)

finally:
    engine.dispose()

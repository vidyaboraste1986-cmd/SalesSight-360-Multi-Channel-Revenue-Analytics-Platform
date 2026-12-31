
from pathlib import Path
from sqlalchemy import create_engine, text

# Connect to the existing database
folder = Path(__file__).resolve().parent
db_path = folder / "salessight360.db"

engine = create_engine(
    f"sqlite:///{db_path.as_posix()}"
)

queries = {
    "1. Total Revenue": """
        SELECT ROUND(SUM(order_amount), 2) AS total_revenue
        FROM orders;
    """,

    "2. Total Orders": """
        SELECT COUNT(*) AS total_orders
        FROM orders;
    """,

    "3. Payment Collection": """
        SELECT ROUND(SUM(payment_amount), 2)
               AS total_collected
        FROM payments;
    """,

    "4. Revenue by Region": """
        SELECT region,
               COUNT(*) AS total_orders,
               ROUND(SUM(order_amount), 2) AS revenue
        FROM orders
        GROUP BY region
        ORDER BY revenue DESC;
    """,

    "5. Revenue by Product": """
        SELECT product,
               COUNT(*) AS total_orders,
               ROUND(SUM(order_amount), 2) AS revenue
        FROM orders
        GROUP BY product
        ORDER BY revenue DESC;
    """,

    "6. Payment Status Summary": """
        SELECT payment_status,
               COUNT(*) AS payment_records,
               ROUND(SUM(payment_amount), 2)
                   AS amount_collected
        FROM payments
        GROUP BY payment_status;
    """,

    "7. Leads by Stage": """
        SELECT stage,
               COUNT(*) AS total_leads
        FROM crm
        GROUP BY stage
        ORDER BY total_leads DESC;
    """,

    "8. Lead Conversion": """
        SELECT
            COUNT(*) AS total_leads,
            SUM(
                CASE WHEN deal_status = 'Won'
                     THEN 1 ELSE 0 END
            ) AS won_leads,
            ROUND(
                100.0 * SUM(
                    CASE WHEN deal_status = 'Won'
                         THEN 1 ELSE 0 END
                ) / COUNT(*),
                2
            ) AS conversion_rate_percent
        FROM crm;
    """,

    "9. Revenue by Sales Representative": """
        SELECT sales_rep,
               COUNT(*) AS total_orders,
               ROUND(SUM(order_amount), 2) AS revenue
        FROM orders
        GROUP BY sales_rep
        ORDER BY revenue DESC;
    """
}

with engine.connect() as connection:
    for title, query in queries.items():
        print("\n" + "=" * 55)
        print(title)
        print("=" * 55)

        result = connection.execute(text(query))
        columns = list(result.keys())
        rows = result.fetchall()

        print(" | ".join(columns))

        for row in rows:
            print(" | ".join(str(value) for value in row))

print("\nSQL business analysis completed!")

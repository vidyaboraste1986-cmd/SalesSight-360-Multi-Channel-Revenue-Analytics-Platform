
import pandas as pd
import random
from datetime import datetime, timedelta
random.seed(42)
n = 5000
regions = ["West", "North", "South", "East", "Central"]
sources = ["Website", "Referral", "Social Media", "Email", "Partner"]
channels = ["Online", "Direct Sales", "Partner"]
products = ["Analytics Pro", "Data Platform", "Enterprise Suite",
            "Consulting Package", "Analytics Starter"]
stages = ["New", "Qualified", "Opportunity", "Proposal",
          "Negotiation", "Closed Won", "Closed Lost"]
reps = ["Amit", "Priya", "Rahul", "Neha", "Arjun"]

start_date = datetime(2025, 1, 1)
end_date = datetime(2026, 9, 30)

def random_date():
    days = (end_date - start_date).days
    return start_date + timedelta(days=random.randint(0, days))

# 1. CRM LEADS DATA
crm = []

for i in range(1, n + 1):
    stage = random.choices(
        stages,
        weights=[8, 14, 20, 17, 11, 22, 8]
    )[0]
    crm.append({
        "lead_id": f"L{i:05d}",
        "lead_date": random_date().date(),
        "customer_id": f"C{random.randint(1, 3500):05d}",
        "region": random.choice(regions),
        "sales_rep": random.choice(reps),
        "lead_source": random.choice(sources),
        "channel": random.choice(channels),
        "product": random.choice(products),
        "stage": stage,
        "deal_status": (
            "Won" if stage == "Closed Won"
            else "Lost" if stage == "Closed Lost"
            else "Open"
        ),
        "deal_value": random.randint(15000, 150000)
    })

crm_df = pd.DataFrame(crm)
crm_df.to_csv("crm.csv", index=False)

# 2. SALES ORDERS DATA
# Only won leads become orders
won_leads = crm_df[crm_df["deal_status"] == "Won"]
orders = []

for i, (_, lead) in enumerate(won_leads.iterrows(), start=1):
    orders.append({
        "order_id": f"O{i:05d}",
        "lead_id": lead["lead_id"],
        "customer_id": lead["customer_id"],
        "order_date": lead["lead_date"],
        "product": lead["product"],
        "region": lead["region"],
        "sales_rep": lead["sales_rep"],
        "channel": lead["channel"],
        "quantity": random.randint(1, 5),
        "order_amount": lead["deal_value"]
    })

orders_df = pd.DataFrame(orders)
orders_df.to_csv("orders.csv", index=False)

# 3. PAYMENTS DATA

payments = []

for i, order in orders_df.iterrows():
    status = random.choices(
        ["Paid", "Partial", "Unpaid"],
        weights=[72, 22, 6]
    )[0]

    if status == "Paid":
        amount = order["order_amount"]
    elif status == "Partial":
        amount = round(
            order["order_amount"] * random.uniform(0.2, 0.8), 2
        )
    else:
        amount = 0

    payments.append({
        "payment_id": f"P{i+1:05d}",
        "order_id": order["order_id"],
        "payment_amount": amount,
        "payment_status": status
    })

payments_df = pd.DataFrame(payments)
payments_df.to_csv("payments.csv", index=False)

# 4. DISPLAY RESULTS
print("SalesSight 360 datasets created successfully!")
print("CRM records:", len(crm_df))
print("Sales orders:", len(orders_df))
print("Payment records:", len(payments_df))

print("\nCRM sample:")
print(crm_df.head())

print("\nOrders sample:")
print(orders_df.head())

print("\nPayments sample:")
print(payments_df.head())

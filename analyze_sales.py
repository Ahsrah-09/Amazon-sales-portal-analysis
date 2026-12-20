"""Corrected analysis of the Amazon India sales data (companion to the notebook).

Usage:  python analyze_sales.py "Amazon Sale Report.csv"

Differences from the notebook:
  * cancelled orders are excluded from units and revenue (the raw file gives 10,766
    cancelled rows an Amount, worth INR 6.9 million)
  * the shipment table counts orders with one consistent groupby (the notebook pastes
    one sorted column next to a differently sorted table, so its order counts are misaligned)
  * postal codes are kept as 6-digit text (no ".0" suffix)
"""
import re
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "Amazon Sale Report.csv"
df = pd.read_csv(path, low_memory=False).drop(columns=["Unnamed: 22"], errors="ignore")
df = df.rename(columns={"Order ID": "Order_ID", "ship-city": "ship_city", "ship-state": "ship_state",
                        "ship-postal-code": "ship_postal_code", "Courier Status": "Courier_Status"})
df = df.drop(columns=["index"]).drop_duplicates()
df["Courier_Status"] = df["Courier_Status"].fillna("Unknown")
df["Amount"] = df["Amount"].fillna(0)
df["Date"] = pd.to_datetime(df["Date"], format="%m-%d-%y")
for col in ["Category", "ASIN", "ship_city", "ship_state"]:
    df[col] = df[col].str.strip().str.upper()
df["ship_city"] = df["ship_city"].apply(
    lambda c: "BANGALORE" if isinstance(c, str) and re.match(r"^(BANGALOR|BENGALUR)(?!.*\()", c) else c)
df["ship_postal_code"] = df["ship_postal_code"].astype("Int64").astype("string")

print("Rows after removing duplicates:", len(df))
sales = df[df.Status != "Cancelled"]
print(f"Cancelled rows: {(df.Status == 'Cancelled').mean():.1%}; "
      f"amount on cancelled rows: INR {df.loc[df.Status == 'Cancelled', 'Amount'].sum():,.0f}")
print(f"Revenue as in notebook: INR {df.Amount.sum():,.0f}  |  net of cancelled: INR {sales.Amount.sum():,.0f}")

print("\nNet revenue and units by category")
print(sales.groupby("Category")[["Amount", "Qty"]].sum().sort_values("Amount", ascending=False).round(0))

print("\nTop 10 cities by net revenue")
print(sales.groupby("ship_city").Amount.sum().sort_values(ascending=False).head(10).round(0))

print("\nNet revenue by month")
print(sales.groupby(sales.Date.dt.strftime("%Y-%m")).Amount.sum().round(0))

print("\nShipment status by fulfilment (correct order counts)")
print(df.groupby(["Courier_Status", "Fulfilment"]).agg(orders=("Order_ID", "size"), qty=("Qty", "sum"),
                                                        amount=("Amount", "sum")).round(0))

print("\nCancellation rate by fulfilment (%)")
print((df.assign(c=df.Status == "Cancelled").groupby("Fulfilment").c.mean() * 100).round(1))

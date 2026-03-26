import csv
from dss_logic import recommend_order, spoilage_risk, markdown_recommendation

print("\n=== RETAIL INVENTORY OPTIMIZATION SYSTEM (RIOS) ===\n")

risk_list = []
with open('data.csv', mode='r') as file:
    reader = csv.DictReader(file)

    for row in reader:
        product = row['Product']
        stock = int(row['Stock_Quantity'])
        reorder = int(row['Reorder_Level'])
        expiry = int(row['Expiration_Days'])
        price = float(row['Unit_Price'])
        sales = int(row['Daily_Sales'])

        order_qty = recommend_order(stock, reorder, sales)
        risk = spoilage_risk(stock, sales, expiry)
        action = markdown_recommendation(risk)

        risk_list.append((product, risk))

        print(f"\nProduct: {product}")
        print(f"Stock Level: {stock}")
        print(f"Recommended Order Quantity: {order_qty}")
        print(f"Spoilage Risk Level: {risk}")
        print(f"Recommended Action: {action}")
        print("-" * 40)

print("\n=== RISK ANALYSIS SUMMARY ===")

# Sort risks: HIGH first, then MEDIUM, then LOW
risk_priority = {"HIGH": 3, "MEDIUM": 2, "LOW": 1}
sorted_risks = sorted(risk_list, key=lambda x: risk_priority[x[1]], reverse=True)

for product, risk in sorted_risks:
    print(f"{product} → {risk}")
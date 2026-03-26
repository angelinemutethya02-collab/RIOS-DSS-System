import tkinter as tk
from tkinter import ttk
import matplotlib.pyplot as plt
from dss_logic import recommend_order, spoilage_risk, markdown_recommendation

# Data storage for charts
products = []
stocks = []
orders = []

def run_dss():
    try:
        product = product_entry.get()
        stock = int(stock_entry.get())
        reorder = int(reorder_entry.get())
        expiry = int(expiry_entry.get())
        sales = int(sales_entry.get())

        order_qty = recommend_order(stock, reorder, sales)
        risk = spoilage_risk(stock, sales, expiry)
        action = markdown_recommendation(risk)

        # Store data for charts
        products.append(product)
        stocks.append(stock)
        orders.append(order_qty)

        # Insert into table
        tree.insert("", "end", values=(product, stock, order_qty, risk, action))

    except Exception as e:
        print(e)

def show_charts():
    if not products:
        print("No data to display")
        return

    # Stock chart
    plt.figure()
    plt.bar(products, stocks)
    plt.title("Stock Levels")
    plt.xlabel("Products")
    plt.ylabel("Stock Quantity")
    plt.show()

    # Orders chart
    plt.figure()
    plt.bar(products, orders)
    plt.title("Recommended Orders")
    plt.xlabel("Products")
    plt.ylabel("Order Quantity")
    plt.show()

# Window
window = tk.Tk()
window.title("RIOS DSS Dashboard")
window.geometry("800x500")

# Frame for inputs
frame = tk.Frame(window)
frame.pack(pady=10)

# Input fields
tk.Label(frame, text="Product").grid(row=0, column=0)
product_entry = tk.Entry(frame)
product_entry.grid(row=0, column=1)

tk.Label(frame, text="Stock").grid(row=1, column=0)
stock_entry = tk.Entry(frame)
stock_entry.grid(row=1, column=1)

tk.Label(frame, text="Reorder Level").grid(row=0, column=2)
reorder_entry = tk.Entry(frame)
reorder_entry.grid(row=0, column=3)

tk.Label(frame, text="Expiry Days").grid(row=1, column=2)
expiry_entry = tk.Entry(frame)
expiry_entry.grid(row=1, column=3)

tk.Label(frame, text="Daily Sales").grid(row=2, column=0)
sales_entry = tk.Entry(frame)
sales_entry.grid(row=2, column=1)

# Buttons
tk.Button(frame, text="Run DSS", command=run_dss).grid(row=2, column=3)
tk.Button(frame, text="Show Charts", command=show_charts).grid(row=2, column=4)

# Table
columns = ("Product", "Stock", "Order", "Risk", "Action")
tree = ttk.Treeview(window, columns=columns, show="headings")

for col in columns:
    tree.heading(col, text=col)

tree.pack(fill="both", expand=True)

window.mainloop()
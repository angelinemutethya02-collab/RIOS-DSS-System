def recommend_order(stock, reorder_level, daily_sales):
    # Suggest how much to order
    if stock < reorder_level:
        return (reorder_level + daily_sales) - stock
    return 0


def spoilage_risk(stock, daily_sales, expiry_days):
    # Check if stock will spoil before selling
    if daily_sales == 0:
        return "HIGH"

    days_to_clear = stock / daily_sales

    if days_to_clear > expiry_days:
        return "HIGH"
    elif days_to_clear == expiry_days:
        return "MEDIUM"
    else:
        return "LOW"


def markdown_recommendation(risk):
    # Suggest discount action
    if risk == "HIGH":
        return "Apply 30% Discount Immediately"
    elif risk == "MEDIUM":
        return "Apply 10% Discount"
    else:
        return "No Discount Needed"
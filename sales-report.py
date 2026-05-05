import csv

total_revenue = 0
revenue_per_product = {}
quantity_per_product = {}

with open("Sales.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        product = row["product"]
        quantity = int(row["quantity"])
        price = float(row["price"])
        revenue = quantity * price
        total_revenue += revenue
        if product in revenue_per_product:
            revenue_per_product[product] += revenue
        else:
            revenue_per_product[product] = revenue

        if product in quantity_per_product:
            quantity_per_product[product] += quantity
        else:
            quantity_per_product[product] = quantity

best_product = max(quantity_per_product, key=quantity_per_product.get)

with open("report.txt", "w") as file:
    file.write("SALES SUMMARY REPORT\n")
    file.write(f"Total Revenue: {total_revenue}\n")
    file.write("Revenue per Product:\n")
    for product, revenue in revenue_per_product.items():
        file.write(f"{product}: {revenue}\n")
    file.write(f"\nBest Selling Product: {best_product}")
print("Report generated successfully!")
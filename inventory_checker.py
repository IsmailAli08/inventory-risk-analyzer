import csv

# Open the inventory CSV file
with open("inventory_data.csv", "r", newline="", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)

    print("PRODUCTS THAT NEED REORDERING")
    print("--------------------------------")

    # Check each product in the inventory
    for row in reader:
        product_id = row["product_id"]
        category = row["category"]
        stock_text = row["stock_level"].strip()

        # Handle inconsistent stock data
        if stock_text.lower() == "out of stock":
            stock_level = 0
        elif stock_text == "":
            print(f"Warning: {product_id} has a missing stock level.")
            continue
        else:
            try:
                stock_level = float(stock_text)
            except ValueError:
                print(f"Warning: {product_id} has an invalid stock level.")
                continue

        reorder_threshold = float(row["reorder_threshold"])

        # Display products that are below their reorder threshold
        if stock_level < reorder_threshold:
            print(f"Product ID: {product_id} | Category: {category}")

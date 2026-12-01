"""
Product Price Comparison & Sorting System (Single-File CLI)
-----------------------------------------------------------
A simple, standalone Python 3 terminal application in a single file.
Uses in-memory sample data (list of dictionaries) with no external libraries
and no GUI.
"""

import sys

# Ensure UTF-8 output on Windows terminals so the Rupee symbol renders cleanly
if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

# Pre-loaded demo/sample product records
products = [
    {"id": "P101", "name": "Samsung Galaxy S24", "category": "Mobile Phones", "store": "Amazon", "price": 59999.0},
    {"id": "P102", "name": "Samsung Galaxy S24", "category": "Mobile Phones", "store": "Flipkart", "price": 57999.0},
    {"id": "P103", "name": "Samsung Galaxy S24", "category": "Mobile Phones", "store": "Local Store", "price": 60500.0},
    {"id": "P104", "name": "Apple iPhone 15", "category": "Mobile Phones", "store": "Amazon", "price": 69999.0},
    {"id": "P105", "name": "Apple iPhone 15", "category": "Mobile Phones", "store": "Flipkart", "price": 68499.0},
    {"id": "P106", "name": "HP Pavilion 15", "category": "Laptops", "store": "Amazon", "price": 58990.0},
    {"id": "P107", "name": "HP Pavilion 15", "category": "Laptops", "store": "Reliance Digital", "price": 57990.0},
    {"id": "P108", "name": "Sony WH-1000XM5", "category": "Electronics", "store": "Flipkart", "price": 25990.0},
    {"id": "P109", "name": "Sony WH-1000XM5", "category": "Electronics", "store": "Croma", "price": 27990.0},
    {"id": "P110", "name": "Logitech MX Master 3S", "category": "Accessories", "store": "Amazon", "price": 8495.0},
]


def format_inr(amount):
    """Format a number in Indian Rupees (INR)."""
    return f"₹{amount:,.0f}" if float(amount).is_integer() else f"₹{amount:,.2f}"


def find_by_id(product_id):
    """Return product dict matching ID (case-insensitive), or None."""
    target = product_id.strip().lower()
    for p in products:
        if p["id"].lower() == target:
            return p
    return None


def get_non_empty(prompt):
    """Prompt until non-empty text is entered."""
    while True:
        val = input(prompt).strip()
        if val:
            return val
        print("[ERROR] Input cannot be empty.")


def get_valid_price(prompt):
    """Prompt until a positive numeric price is entered."""
    while True:
        raw = input(prompt).strip()
        try:
            price = float(raw)
            if price <= 0:
                print("[ERROR] Price must be greater than zero.")
                continue
            return round(price, 2)
        except ValueError:
            print("[ERROR] Please enter a valid number.")


def show_table(items, title="PRODUCT LIST"):
    """Print products in a clean formatted table."""
    if not items:
        print("\n[INFO] No products to display.")
        return

    print(f"\n--- {title} ---")
    print(f"{'ID':<6} {'Product Name':<24} {'Category':<15} {'Store':<18} {'Price'}")
    print("-" * 78)
    for p in items:
        print(
            f"{p['id']:<6} {p['name'][:23]:<24} {p['category'][:14]:<15} "
            f"{p['store'][:17]:<18} {format_inr(p['price'])}"
        )
    print("-" * 78)


def add_product():
    """Add a new product to the list."""
    print("\n--- Add New Product ---")
    pid = get_non_empty("Enter Product ID (e.g., P111): ")
    if find_by_id(pid):
        print(f"[ERROR] Product ID '{pid}' already exists.")
        return

    name = get_non_empty("Enter Product Name: ")
    category = get_non_empty("Enter Category: ")
    store = get_non_empty("Enter Store Name: ")
    price = get_valid_price("Enter Price (INR): ")

    products.append({
        "id": pid,
        "name": name,
        "category": category,
        "store": store,
        "price": price,
    })
    print(f"[SUCCESS] Added '{name}' ({format_inr(price)}).")


def search_product():
    """Search products by ID or Name."""
    if not products:
        print("\n[INFO] Product list is empty.")
        return
    query = get_non_empty("\nEnter Product ID or Name to search: ").lower()
    matches = [p for p in products if query in p["id"].lower() or query in p["name"].lower()]
    if matches:
        show_table(matches, title=f"SEARCH RESULTS FOR '{query}'")
    else:
        print(f"[INFO] No products found matching '{query}'.")


def compare_prices():
    """Compare prices of the same product across stores."""
    if not products:
        print("\n[INFO] Product list is empty.")
        return
    query = get_non_empty("\nEnter Product Name to compare: ").lower()
    matches = [p for p in products if query in p["name"].lower()]
    if not matches:
        print(f"[INFO] No product found matching '{query}'.")
        return

    # Sort matches from lowest to highest price
    matches = bubble_sort(matches, key="price", reverse=False)
    cheapest = matches[0]
    highest = matches[-1]
    savings = highest["price"] - cheapest["price"]

    print(f"\nProduct: {cheapest['name']} (Demo/Sample Prices)\n")
    print(f"{'Store Name':<20}{'Price'}")
    print("-" * 32)
    for item in matches:
        print(f"{item['store']:<20}{format_inr(item['price'])}")

    print(f"\nCheapest Store: {cheapest['store']}")
    print(f"Lowest Price: {format_inr(cheapest['price'])}")
    print(f"Highest Price: {format_inr(highest['price'])}")
    print(f"Potential Savings: {format_inr(savings)}")


def bubble_sort(items, key="price", reverse=False):
    """Sort a copy of items using Bubble Sort."""
    arr = list(items)
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            a = arr[j][key].lower() if key == "name" else arr[j][key]
            b = arr[j + 1][key].lower() if key == "name" else arr[j + 1][key]
            if (a < b) if reverse else (a > b):
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr


def find_cheapest():
    """Display the cheapest product(s)."""
    if not products:
        print("\n[INFO] Product list is empty.")
        return
    low = min(p["price"] for p in products)
    show_table([p for p in products if p["price"] == low], title="CHEAPEST PRODUCT")


def find_most_expensive():
    """Display the most expensive product(s)."""
    if not products:
        print("\n[INFO] Product list is empty.")
        return
    high = max(p["price"] for p in products)
    show_table([p for p in products if p["price"] == high], title="MOST EXPENSIVE PRODUCT")


def update_product():
    """Update a product by ID."""
    if not products:
        print("\n[INFO] Product list is empty.")
        return
    pid = get_non_empty("\nEnter Product ID to update: ")
    product = find_by_id(pid)
    if not product:
        print(f"[ERROR] Product ID '{pid}' not found.")
        return

    print("Press Enter to keep current value.")
    name = input(f"New Name [{product['name']}]: ").strip()
    cat = input(f"New Category [{product['category']}]: ").strip()
    store = input(f"New Store [{product['store']}]: ").strip()
    raw_price = input(f"New Price [{product['price']}]: ").strip()

    if raw_price:
        try:
            parsed = float(raw_price)
            if parsed <= 0:
                print("[ERROR] Price must be greater than zero. Keeping old price.")
            else:
                product["price"] = round(parsed, 2)
        except ValueError:
            print("[ERROR] Invalid price. Keeping old price.")

    if name:
        product["name"] = name
    if cat:
        product["category"] = cat
    if store:
        product["store"] = store

    print(f"[SUCCESS] Product '{product['id']}' updated.")


def delete_product():
    """Delete a product by ID."""
    if not products:
        print("\n[INFO] Product list is empty.")
        return
    pid = get_non_empty("\nEnter Product ID to delete: ")
    product = find_by_id(pid)
    if not product:
        print(f"[ERROR] Product ID '{pid}' not found.")
        return

    products.remove(product)
    print(f"[SUCCESS] Product '{product['id']}' deleted.")


def main():
    """Run the CLI menu loop."""
    while True:
        print("\n========================================")
        print(" PRODUCT PRICE COMPARISON SYSTEM")
        print("========================================")
        print("1. Add New Product")
        print("2. View All Products")
        print("3. Search Product")
        print("4. Compare Product Prices")
        print("5. Sort Products (Low to High)")
        print("6. Sort Products (High to Low)")
        print("7. Sort Products by Name")
        print("8. Find Cheapest Product")
        print("9. Find Most Expensive Product")
        print("10. Update Product")
        print("11. Delete Product")
        print("12. Exit")
        print("========================================")

        choice = input("Enter your choice (1-12): ").strip()

        if choice == "1":
            add_product()
        elif choice == "2":
            show_table(products, title="ALL PRODUCTS (DEMO/SAMPLE)")
        elif choice == "3":
            search_product()
        elif choice == "4":
            compare_prices()
        elif choice == "5":
            show_table(bubble_sort(products, "price", reverse=False), title="SORTED: LOW TO HIGH")
        elif choice == "6":
            show_table(bubble_sort(products, "price", reverse=True), title="SORTED: HIGH TO LOW")
        elif choice == "7":
            show_table(bubble_sort(products, "name", reverse=False), title="SORTED: BY NAME (A-Z)")
        elif choice == "8":
            find_cheapest()
        elif choice == "9":
            find_most_expensive()
        elif choice == "10":
            update_product()
        elif choice == "11":
            delete_product()
        elif choice == "12":
            print("\nGoodbye!")
            break
        else:
            print("[ERROR] Invalid choice. Enter 1-12.")


if __name__ == "__main__":
    main()

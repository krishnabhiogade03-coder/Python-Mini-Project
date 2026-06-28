# Inventory Management System

inventory = []
transactions = []

# Add Product
def add_product():
    pid = input("Enter Product ID: ")
    name = input("Enter Product Name: ")
    category = input("Enter Category: ")
    price = float(input("Enter Price: "))
    quantity = int(input("Enter Quantity: "))
    reorder = int(input("Enter Reorder Level: "))

    product = {
        "id": pid,
        "name": name,
        "category": category,
        "price": price,
        "quantity": quantity,
        "reorder": reorder
    }

    inventory.append(product)
    print("Product Added Successfully!")

# View Inventory
def view_inventory():
    if len(inventory) == 0:
        print("Inventory is Empty!")
        return

    print("\n------ INVENTORY ------")

    for product in inventory:
        print("ID:", product["id"])
        print("Name:", product["name"])
        print("Category:", product["category"])
        print("Price:", product["price"])
        print("Quantity:", product["quantity"])
        print("Reorder Level:", product["reorder"])
        print("-" * 30)

# Stock In
def stock_in():
    pid = input("Enter Product ID: ")

    for product in inventory:
        if product["id"] == pid:
            qty = int(input("Enter Quantity to Add: "))
            product["quantity"] += qty

            transactions.append(
                f"Stock In: {qty} units added to {pid}"
            )

            print("Stock Updated!")
            return

    print("Product Not Found!")

# Stock Out
def stock_out():
    pid = input("Enter Product ID: ")

    for product in inventory:
        if product["id"] == pid:

            qty = int(input("Enter Quantity to Remove: "))

            if qty <= product["quantity"]:
                product["quantity"] -= qty

                transactions.append(
                    f"Stock Out: {qty} units removed from {pid}"
                )

                print("Stock Removed!")
            else:
                print("Insufficient Stock!")

            return

    print("Product Not Found!")

# Low Stock Alert
def low_stock_alert():

    print("\n------ LOW STOCK PRODUCTS ------")

    found = False

    for product in inventory:
        if product["quantity"] <= product["reorder"]:

            found = True

            print(product["id"],
                  product["name"],
                  "Quantity:", product["quantity"])

    if not found:
        print("No Low Stock Products")

# Generate Report
def generate_report():

    total_products = len(inventory)
    total_value = 0
    categories = set()

    for product in inventory:
        total_value += product["price"] * product["quantity"]
        categories.add(product["category"])

    print("\n------ INVENTORY REPORT ------")
    print("Total Products:", total_products)
    print("Total Inventory Value: Rs.", total_value)
    print("Categories:", categories)

# Transaction History
def show_transactions():

    print("\n------ TRANSACTION HISTORY ------")

    if len(transactions) == 0:
        print("No Transactions Yet")
    else:
        for t in transactions:
            print(t)

# Main Menu
while True:

    print("\n===== INVENTORY MANAGEMENT SYSTEM =====")
    print("1. Add Product")
    print("2. View Inventory")
    print("3. Stock In")
    print("4. Stock Out")
    print("5. Low Stock Alert")
    print("6. Generate Report")
    print("7. Transaction History")
    print("8. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_product()

    elif choice == "2":
        view_inventory()

    elif choice == "3":
        stock_in()

    elif choice == "4":
        stock_out()

    elif choice == "5":
        low_stock_alert()

    elif choice == "6":
        generate_report()

    elif choice == "7":
        show_transactions()

    elif choice == "8":
        print("Program Ended!")
        break

    else:
        print("Invalid Choice!")
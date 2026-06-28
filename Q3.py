# ==============================
# PERSONAL EXPENSE TRACKER
# ==============================

expenses = []

# Set Monthly Budget
budget = float(input("Enter Monthly Budget (Rs.): "))

# Function to Add Expense
def add_expense():
    try:
        description = input("Enter Expense Description: ")
        category = input("Enter Category (Food/Travel/Bills/Entertainment/Other): ")
        amount = float(input("Enter Amount: "))

        if amount <= 0:
            print("Amount must be greater than 0!")
            return

        date = input("Enter Date (DD-MM-YYYY): ")

        expense = {
            "description": description,
            "category": category,
            "amount": amount,
            "date": date
        }

        expenses.append(expense)
        print("Expense Added Successfully!")

    except ValueError:
        print("Invalid Amount Entered!")

# Function to View Expenses
def view_expenses():

    if len(expenses) == 0:
        print("No Expenses Found!")
        return

    print("\n===== ALL EXPENSES =====")

    print("{:<5} {:<20} {:<15} {:<10} {:<15}".format(
        "No", "Description", "Category", "Amount", "Date"))

    for i, expense in enumerate(expenses, start=1):
        print("{:<5} {:<20} {:<15} {:<10} {:<15}".format(
            i,
            expense["description"],
            expense["category"],
            expense["amount"],
            expense["date"]
        ))

# Function for Category Summary
def category_summary():

    if len(expenses) == 0:
        print("No Expenses Found!")
        return

    summary = {}

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        if category in summary:
            summary[category] += amount
        else:
            summary[category] = amount

    print("\n===== CATEGORY SUMMARY =====")

    for category, total in summary.items():
        print(category, ":", total)

# Function for Budget Report
def budget_report():

    if len(expenses) == 0:
        print("No Expenses Found!")
        return

    total_spent = 0

    for expense in expenses:
        total_spent += expense["amount"]

    remaining = budget - total_spent
    used_percent = (total_spent / budget) * 100

    print("\n===== BUDGET REPORT =====")
    print("Total Spent   : Rs.", total_spent)
    print("Budget Limit  : Rs.", budget)
    print("Remaining     : Rs.", remaining)
    print("Used          : {:.2f}%".format(used_percent))

    if used_percent >= 100:
        print("WARNING: Budget Exceeded!")
    elif used_percent >= 80:
        print("WARNING: You have used more than 80% of your budget!")

    # Top Spending Category
    summary = {}

    for expense in expenses:
        category = expense["category"]

        if category in summary:
            summary[category] += expense["amount"]
        else:
            summary[category] = expense["amount"]

    top_category = max(summary, key=summary.get)

    print("Top Category  :", top_category,
          "(Rs.", summary[top_category], ")")

# Main Program
while True:

    print("\n===== PERSONAL EXPENSE TRACKER =====")
    print("Monthly Budget: Rs.", budget)

    print("\n1. Add Expense")
    print("2. View Expenses")
    print("3. Category Summary")
    print("4. Budget Report")
    print("5. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        category_summary()

    elif choice == "4":
        budget_report()

    elif choice == "5":
        print("Thank You for Using Personal Expense Tracker!")
        break

    else:
        print("Invalid Choice! Please Try Again.")
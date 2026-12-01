from expenses import addExpense, deleteExpense, getAllExpenses, searchExpense, updateExpense
from reports import exportToCSV, totalExpenses
from validation import CATEGORIES


def showMenu():
    print("\n" + "=" * 40)
    print("           EXPENSE TRACKER")
    print("=" * 40)
    print("1. Add Expense")
    print("2. Show All Expenses")
    print("3. Edit Expense")
    print("4. Delete Expense")
    print("5. Search Expense")
    print("6. Show Total Expenses")
    print("7. Show Categories")
    print("8. Export to CSV")
    print("0. Exit")
    print("=" * 40)


def showExpense(expense):
    print(f'ID: {expense["id"]}')
    print(f'Title: {expense["title"]}')
    print(f'Amount: {expense["amount"]:.2f}')
    print(f'Category: {expense["category"].title()}')
    print(f'Date: {expense["date"]}')


def showAllExpenses():
    expenses = getAllExpenses()

    if not expenses:
        print("No expenses found.")
        return

    for index, expense in enumerate(expenses, start=1):
        print(f"\nExpense {index}")
        showExpense(expense)


def addExpenseFromInput():
    title = input("Title: ")
    amount = input("Amount: ")
    category = input("Category: ")
    expense = addExpense(title, amount, category)
    print("Expense added successfully.")
    showExpense(expense)


def editExpenseFromInput():
    expenseID = input("Enter expense ID to edit: ").strip()
    title = input("New title: ")
    amount = input("New amount: ")
    category = input("New category: ")
    expense = updateExpense(expenseID, title, amount, category)
    print("Expense updated successfully.")
    showExpense(expense)


def searchExpenseFromInput():
    expenseID = input("Enter expense ID to search: ").strip()
    expense = searchExpense(expenseID)
    showExpense(expense)


def deleteExpenseFromInput():
    expenseID = input("Enter expense ID to delete: ").strip()
    deleteExpense(expenseID)
    print("Expense deleted successfully.")


def showCategories():
    print("Categories:")
    for category in CATEGORIES:
        print(f"- {category.title()}")


def startApp():
    while True:
        showMenu()
        choice = input("Choose an option: ").strip()

        if choice == "0":
            print("Goodbye!")
            break

        try:
            if choice == "1":
                addExpenseFromInput()
            elif choice == "2":
                showAllExpenses()
            elif choice == "3":
                editExpenseFromInput()
            elif choice == "4":
                deleteExpenseFromInput()
            elif choice == "5":
                searchExpenseFromInput()
            elif choice == "6":
                print(f"Total expenses: {totalExpenses():.2f}")
            elif choice == "7":
                showCategories()
            elif choice == "8":
                filePath = exportToCSV()
                print(f"Expenses exported to: {filePath}")
            else:
                print("Invalid option. Choose a number from 0 to 8.")
        except (ValueError, LookupError, OSError) as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    startApp()
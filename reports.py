import csv
import os
from expenses import getAllExpenses


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(BASE_DIR, "data", "expenses.csv")


def totalExpenses():
    expenses = getAllExpenses()
    total = 0

    for e in expenses:
        total += e["amount"]

    return total


def exportToCSV():
    expenses = getAllExpenses()

    filePath = CSV_FILE
    os.makedirs(os.path.dirname(filePath), exist_ok=True)

    fieldNames = ["id", "title", "amount", "category", "date"]

    with open(filePath, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldNames)
        writer.writeheader()
        writer.writerows(expenses)

    return filePath
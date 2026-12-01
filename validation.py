from exceptions import invalidExpense


CATEGORIES = [
    "food",
    "shopping",
    "education",
    "health",
    "entertainment",
    "other"
]


def validateTitle(title):
    title = title.strip()

    if not title:
        invalidExpense("Title cannot be empty!")

    return title


def validateAmount(amount):
    try:
        amount = float(amount)

    except (TypeError, ValueError):
        invalidExpense("Amount must be a number!")

    if amount <= 0 or amount == float("inf") or amount != amount:
        invalidExpense("Amount must be greater than 0!")

    return amount


def validateCategory(category):
    category = category.strip().lower()

    if category not in CATEGORIES:
        invalidExpense("Invalid category!")

    return category
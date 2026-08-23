"""Summarize a small list of personal expenses."""


def summarize_expenses(expenses):
    """Return the total spent and the largest expense."""
    if not expenses:
        return 0, None

    total = sum(amount for _, amount in expenses)
    largest = max(expenses, key=lambda expense: expense[1])
    return total, largest


expenses = [
    ("Groceries", 42.50),
    ("Transport", 18.00),
    ("Books", 27.99),
    ("Snacks", 6.25),
    ("Coffee", 4.75),
]

total, largest = summarize_expenses(expenses)
print(f"Total spent: ${total:.2f}")
print(f"Largest expense: {largest[0]} (${largest[1]:.2f})")

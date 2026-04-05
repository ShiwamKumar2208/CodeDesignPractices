# =========================
# DOMAIN MODELS
# =========================

class Item:
    def __init__(self, name, price, category):
        self.name = name
        self.price = price
        self.category = category


class Bill:
    def __init__(self, subtotal, tax, discount, total):
        self.subtotal = subtotal
        self.tax = tax
        self.discount = discount
        self.total = total


# =========================
# TAX STRATEGIES
# =========================

def food_tax(item):
    return item.price * 0.05


def electronics_tax(item):
    return item.price * 0.18


def default_tax(item):
    return item.price * 0.1


def get_tax_strategy():
    def tax_strategy(items):
        total_tax = 0
        for item in items:
            if item.category == "food":
                total_tax += food_tax(item)
            elif item.category == "electronics":
                total_tax += electronics_tax(item)
            else:
                total_tax += default_tax(item)
        return total_tax

    return tax_strategy


# =========================
# DISCOUNT STRATEGIES
# =========================

def no_discount(amount):
    return 0


def festival_discount(amount):
    return amount * 0.2


def premium_discount(amount):
    return amount * 0.1


def get_discount_strategy(user_type="normal", festival=False):
    if festival:
        return festival_discount
    elif user_type == "premium":
        return premium_discount
    else:
        return no_discount


# =========================
# CORE LOGIC (DRY + ORTHOGONAL)
# =========================

def calculate_bill(items, tax_strategy, discount_strategy):
    subtotal = sum(item.price for item in items)

    tax = tax_strategy(items)
    discount = discount_strategy(subtotal + tax)

    total = subtotal + tax - discount

    return Bill(subtotal, tax, discount, total)


# =========================
# OUTPUT (SEPARATE CONCERNS)
# =========================

def print_invoice(bill):
    print("=== INVOICE ===")
    print(f"Subtotal: {bill.subtotal}")
    print(f"Tax: {bill.tax}")
    print(f"Discount: {bill.discount}")
    print(f"Total: {bill.total}")


def print_receipt(bill):
    print("=== RECEIPT ===")
    print(f"Amount Paid: {bill.total}")


# =========================
# DEMO RUN
# =========================

if __name__ == "__main__":
    items = [
        Item("Apple", 100, "food"),
        Item("Headphones", 1000, "electronics"),
        Item("Book", 300, "other")
    ]

    tax_strategy = get_tax_strategy()
    discount_strategy = get_discount_strategy(user_type="premium", festival=True)

    bill = calculate_bill(items, tax_strategy, discount_strategy)

    print_invoice(bill)
    print()
    print_receipt(bill)
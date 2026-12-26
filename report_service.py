def total(expenses):
    return sum(e.amount for e in expenses)


def monthly_report(expenses):
    result = {}
    for e in expenses:
        month = e.date[:7]
        result[month] = result.get(month, 0) + e.amount
    return result


def count(expenses):
    return len(expenses)


def is_empty(expenses):
    return not expenses


def category_report(expenses):
    result = {}
    for e in expenses:
        result[e.category] = result.get(e.category, 0) + e.amount
    return result

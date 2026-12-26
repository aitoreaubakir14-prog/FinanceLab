from enum import Enum


class Currency(Enum):
    KZT = "₸"


def format_money(amount, currency):
    return f"{amount:,.2f} {currency.value}"

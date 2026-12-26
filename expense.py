class Expense:
    def __init__(self, category, amount, date):
        self.category = category
        self.set_amount(amount)
        self.date = date

    def set_amount(self, value):
        if value < 0:
            raise ValueError("Сома теріс болмайды")
        self.amount = value

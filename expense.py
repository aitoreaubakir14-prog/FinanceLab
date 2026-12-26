class Expense:
    def __init__(self, category, amount, date):
        self.category = category
        self._amount = 0
        self.set_amount(amount)
        self.date = date

    @property
    def amount(self):
        return self._amount

    def set_amount(self, value):
        if value < 0:
            raise ValueError("Сома теріс болмайды")
        self._amount = value

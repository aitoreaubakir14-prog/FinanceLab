import unittest
from currency import Currency, format_money


class CurrencyTest(unittest.TestCase):
    def test_format(self):
        self.assertEqual(format_money(1000, Currency.KZT), "1,000.00 ₸")
        self.assertEqual(format_money(5, Currency.USD), "5.00 $")
        self.assertEqual(format_money(7.5, Currency.EUR), "7.50 €")


if __name__ == "__main__":
    unittest.main()

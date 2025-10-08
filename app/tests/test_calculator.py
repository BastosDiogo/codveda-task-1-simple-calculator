import unittest
from app.services.calculator import Calculator
import random

class TestCalculator(unittest.TestCase):

    def test_addition(self):
        number_1 = random.randrange(0, 100)
        number_2 = random.randrange(0, 100)
        run_sum = Calculator(number_1, number_2).addition()['success']
        expected = number_1 + number_2
        self.assertEqual(run_sum, expected)

    def test_subtraction(self):
        number_1 = 10
        number_2 = 2
        run_sum = Calculator(number_1, number_2).subtraction()['success']
        expected = 8
        self.assertEqual(run_sum, expected)

    def test_multiplication(self):
        number_1 = 10
        number_2 = 2
        run_sum = Calculator(number_1, number_2).multiplication()['success']
        expected = 20
        self.assertEqual(run_sum, expected)

    def test_division_by_zero(self):
        number_1 = random.randrange(0, 100)
        number_2 = 0
        run_sum = Calculator(number_1, number_2).division()['ERRO']
        self.assertTrue(isinstance(run_sum, str))

if __name__ == '__main__':
    unittest.main()

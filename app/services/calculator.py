from decimal import Decimal
import logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')


class Calculator():
    """A class that performs basic arithmetic operations: addition, subtraction, multiplication and division."""
    def __init__(self, number_1:float, number_2:float):
        self._number_1 = Decimal(str(number_1))
        self._number_2 = Decimal(str(number_2))

    @property
    def number_1(self):
        return self._number_1

    @property
    def number_2(self):
        return self._number_2


    def addition(self):
        return {'success': sum((self.number_1, self.number_2))}

    def subtraction(self):
        return {'success': (self.number_1 - self.number_2)}

    def multiplication(self):
        return {'success': (self.number_1 * self.number_2)}

    def division(self):
        if self.number_2 == 0:
            message = 'Division by zero.'
            logging.warning(message)
            return {'ERRO': message}

        return {'success': (self.number_1 / self.number_2)}

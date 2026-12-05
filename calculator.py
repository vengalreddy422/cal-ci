"""
Simple calculator application for CI/CD testing.
"""


class Calculator:
    """Perform basic mathematical operations."""

    def add(self, a, b):
        """Return the sum of two numbers."""
        return a + b

    def subtract(self, a, b):
        """Return the difference between two numbers."""
        return a - b

    def multiply(self, a, b):
        """Return the product of two numbers."""
        return a * b

    def divide(self, a, b):
        """Divide two numbers."""
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b

    @staticmethod
    def is_even(n):
        """Check whether a number is even."""
        return n % 2 == 0

    @staticmethod
    def factorial(n):
        """Return factorial of a non-negative number."""
        if n < 0:
            raise ValueError("Negative numbers not allowed")

        result = 1
        for i in range(2, n + 1):
            result *= i

        return result


# Run the calculator directly
if __name__ == "__main__":
    calc = Calculator()

    print("Addition:", calc.add(10, 5))
    print("Subtraction:", calc.subtract(10, 5))
    print("Multiplication:", calc.multiply(10, 5))
    print("Division:", calc.divide(10, 5))
    print("Is Even:", calc.is_even(4))
    print("Factorial:", calc.factorial(5))
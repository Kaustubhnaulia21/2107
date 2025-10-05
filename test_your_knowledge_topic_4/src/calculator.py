class Calculator:
    def __init__(self):
        """Initialize the calculator with an internal value of 0."""
        self.value = 0

    def add(self, num1):
        """Add a number to the internal value and return self for chaining."""
        self.value += num1
        return self

    def get_answer(self):
        """Return the current internal value."""
        return self.value

    def subtract(self, num):
        """Subtract a number from the internal value and return self for chaining."""
        self.value -= num
        return self

    def multiply(self, num):
        """Multiply the internal value by a number and return self for chaining."""
        self.value *= num
        return self

    def power(self, num):
        """Raise the internal value to a power and return self for chaining."""
        self.value **= num
        return self

    def reset(self):
        """Reset the internal value to 0 and return self for chaining."""
        self.value = 0
        return self
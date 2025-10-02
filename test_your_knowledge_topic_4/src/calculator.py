# Student name:
# Student ID:

class Calculator:
    def __init__(self):
        # Initialize internal value to 0
        self.value = 0

    def add(self,num1):
        self.value += num1
        return self
    
    def get_answer(self):
        return self.value
    
    def subtract(self,num):
        self.value -= num
        return self

    def multiply(self, num):
        self.value *= num
        return self
    
    def power(self, num):
        self.value **= num
        return self
    
    def reset(self):
        self.value = 0
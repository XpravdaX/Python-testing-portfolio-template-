class Calculator:
    """Класс калькулятора для демонстрации unit-тестов"""
    
    def add(self, a, b):
        """Сложение двух чисел"""
        if not (isinstance(a, (int, float)) and isinstance(b, (int, float))):
            raise ValueError("Both arguments must be numbers")
        return a + b
    
    def subtract(self, a, b):
        """Вычитание"""
        if not (isinstance(a, (int, float)) and isinstance(b, (int, float))):
            raise ValueError("Both arguments must be numbers")
        return a - b
    
    def multiply(self, a, b):
        """Умножение"""
        if not (isinstance(a, (int, float)) and isinstance(b, (int, float))):
            raise ValueError("Both arguments must be numbers")
        return a * b
    
    def divide(self, a, b):
        """Деление"""
        if not (isinstance(a, (int, float)) and isinstance(b, (int, float))):
            raise ValueError("Both arguments must be numbers")
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        return a / b
    
    def power(self, base, exponent):
        """Возведение в степень"""
        if not (isinstance(base, (int, float)) and isinstance(exponent, (int, float))):
            raise ValueError("Both arguments must be numbers")
        return base ** exponent
    
    def factorial(self, n):
        """Вычисление факториала"""
        if not isinstance(n, int):
            raise ValueError("Argument must be an integer")
        if n < 0:
            raise ValueError("Factorial is not defined for negative numbers")
        if n == 0:
            return 1
        result = 1
        for i in range(1, n + 1):
            result *= i
        return result
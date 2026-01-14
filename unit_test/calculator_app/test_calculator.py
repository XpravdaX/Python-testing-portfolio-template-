import pytest
from calculator import Calculator

class TestCalculator:
    """Unit-тесты для калькулятора"""
    
    @pytest.fixture
    def calc(self):
        """Создание экземпляра калькулятора"""
        return Calculator()
    
    # Тесты сложения
    def test_add_integers(self, calc):
        """Сложение целых чисел"""
        assert calc.add(2, 3) == 5
        assert calc.add(-1, 1) == 0
        assert calc.add(0, 0) == 0
    
    def test_add_floats(self, calc):
        """Сложение чисел с плавающей точкой"""
        assert calc.add(2.5, 3.5) == 6.0
        assert calc.add(0.1, 0.2) == pytest.approx(0.3)
    
    def test_add_invalid_input(self, calc):
        """Проверка обработки невалидных данных"""
        with pytest.raises(ValueError):
            calc.add("2", 3)
        with pytest.raises(ValueError):
            calc.add(2, "3")
        with pytest.raises(ValueError):
            calc.add([], 3)
    
    # Тесты вычитания
    def test_subtract(self, calc):
        """Вычитание чисел"""
        assert calc.subtract(5, 3) == 2
        assert calc.subtract(3, 5) == -2
        assert calc.subtract(0, 0) == 0
    
    # Тесты умножения
    def test_multiply(self, calc):
        """Умножение чисел"""
        assert calc.multiply(4, 5) == 20
        assert calc.multiply(-2, 3) == -6
        assert calc.multiply(0, 100) == 0
    
    # Тесты деления
    def test_divide(self, calc):
        """Деление чисел"""
        assert calc.divide(10, 2) == 5
        assert calc.divide(5, 2) == 2.5
        assert calc.divide(0, 5) == 0
    
    def test_divide_by_zero(self, calc):
        """Деление на ноль"""
        with pytest.raises(ZeroDivisionError):
            calc.divide(5, 0)
    
    # Тесты возведения в степень
    def test_power(self, calc):
        """Возведение в степень"""
        assert calc.power(2, 3) == 8
        assert calc.power(5, 0) == 1
        assert calc.power(4, 0.5) == 2
    
    # Тесты факториала
    def test_factorial(self, calc):
        """Вычисление факториала"""
        assert calc.factorial(0) == 1
        assert calc.factorial(1) == 1
        assert calc.factorial(5) == 120
        assert calc.factorial(10) == 3628800
    
    def test_factorial_negative(self, calc):
        """Факториал отрицательного числа"""
        with pytest.raises(ValueError):
            calc.factorial(-5)
    
    def test_factorial_invalid_input(self, calc):
        """Невалидный ввод для факториала"""
        with pytest.raises(ValueError):
            calc.factorial(5.5)
        with pytest.raises(ValueError):
            calc.factorial("5")
    
    # Параметризованные тесты
    @pytest.mark.parametrize("a,b,expected", [
        (1, 2, 3),
        (-1, 1, 0),
        (0, 0, 0),
        (2.5, 3.5, 6.0)
    ])
    def test_add_parameterized(self, calc, a, b, expected):
        """Параметризованный тест сложения"""
        assert calc.add(a, b) == expected
    
    # Тесты с фикстурами
    @pytest.fixture
    def sample_numbers(self):
        """Фикстура с примерными числами"""
        return [(1, 2), (3, 4), (5, 6)]
    
    def test_add_with_fixture(self, calc, sample_numbers):
        """Тест с использованием фикстуры"""
        for a, b in sample_numbers:
            result = calc.add(a, b)
            assert result == a + b
    
    # Маркировка тестов
    @pytest.mark.slow
    def test_large_factorial(self, calc):
        """Медленный тест для больших вычислений"""
        assert calc.factorial(20) == 2432902008176640000
    
    @pytest.mark.skip(reason="Тест временно отключен")
    def test_skipped_test(self, calc):
        """Пропущенный тест"""
        assert False  # Этот код не выполнится
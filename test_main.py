import pytest
from main import format_user_name, calculate_factorial, filter_and_sum


def test_format_user_name_default_title():
    """Тест: Форматування імені з титулом за замовчуванням"""
    result = format_user_name("John", "Doe")
    assert result == "Mr. John Doe"


def test_format_user_name_custom_title():
    """Тест: Форматування імені з власним титулом"""
    result = format_user_name("Jane", "Smith", "Dr.")
    assert result == "Dr. Jane Smith"


def test_format_user_name_with_spaces():
    """Тест: Форматування імені з зайвими пробілами"""
    result = format_user_name("  Alice  ", "  Johnson  ", "  Ms.  ")
    assert result == "Ms. Alice Johnson"


def test_format_user_name_empty_input():
    """Тест: Порожні вхідні дані"""
    result = format_user_name("", "Doe")
    assert result == "Invalid input"
    
    result = format_user_name("John", "")
    assert result == "Invalid input"
    
    result = format_user_name("", "")
    assert result == "Invalid input"


def test_format_user_name_whitespace_only():
    """Тест: Тільки пробіли у вхідних даних"""
    result = format_user_name("   ", "Doe")
    assert result == "Invalid input"
    
    result = format_user_name("John", "   ")
    assert result == "Invalid input"


def test_calculate_factorial_base_cases():
    """Тест: Базові випадки факторіалу"""
    assert calculate_factorial(0) == 1
    assert calculate_factorial(1) == 1


def test_calculate_factorial_normal_cases():
    """Тест: Звичайні випадки факторіалу"""
    assert calculate_factorial(3) == 6   # 3! = 3 * 2 * 1 = 6
    assert calculate_factorial(4) == 24  # 4! = 4 * 3 * 2 * 1 = 24
    assert calculate_factorial(5) == 120 # 5! = 5 * 4 * 3 * 2 * 1 = 120


def test_calculate_factorial_negative_number():
    """Тест: Від'ємне число для факторіалу"""
    with pytest.raises(ValueError, match="Factorial is not defined for negative numbers"):
        calculate_factorial(-1)
    
    with pytest.raises(ValueError, match="Factorial is not defined for negative numbers"):
        calculate_factorial(-5)


def test_filter_and_sum_default_threshold():
    """Тест: Фільтрація з порогом за замовчуванням (0.0)"""
    result = filter_and_sum(-5, 0, 3, 7, -2, 10)
    assert result == 20.0  # 3 + 7 + 10 = 20


def test_filter_and_sum_custom_threshold():
    """Тест: Фільтрація з власним порогом"""
    result = filter_and_sum(1, 5, 10, 15, 20, threshold=8.0)
    assert result == 45.0  # 10 + 15 + 20 = 45


def test_filter_and_sum_no_arguments():
    """Тест: Без аргументів"""
    result = filter_and_sum()
    assert result == 0.0


def test_filter_and_sum_all_below_threshold():
    """Тест: Всі значення менше порогу"""
    result = filter_and_sum(1, 2, 3, threshold=10.0)
    assert result == 0.0


def test_filter_and_sum_mixed_types():
    """Тест: Змішані типи int та float"""
    result = filter_and_sum(1, 2.5, 3, 4.7, threshold=2.0)
    assert result == 10.2  # 2.5 + 3 + 4.7 = 10.2


def test_filter_and_sum_negative_threshold():
    """Тест: Від'ємний поріг"""
    result = filter_and_sum(-10, -5, -1, 0, 5, threshold=-3.0)
    assert result == 4.0  # -1 + 0 + 5 = 4
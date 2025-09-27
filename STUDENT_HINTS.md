# Підказки для студентів - Python Functions

## 🎯 Мета завдання
Ви маєте реалізувати три функції, які демонструють ключові аспекти роботи з функціями у Python: параметри за замовчуванням, рекурсію з обробкою винятків, та змінну кількість аргументів (*args).

## 💡 Загальні підказки по функціях

### Базова структура функції:
```python
def function_name(parameters):
    """Docstring - опис функції"""
    # Ваша логіка тут
    return result
```

### Type hints (підказки типів):
```python
def my_function(param1: int, param2: str = "default") -> str:
    return f"{param2}: {param1}"
```

---

## � 1. format_user_name - Підказки

### Структура:
```python
def format_user_name(first_name: str, last_name: str, title: str = "Mr.") -> str:
    # Крок 1: Обрізати пробіли
    first_name = first_name.strip()
    last_name = last_name.strip()
    title = title.strip()
    
    # Крок 2: Перевірити чи не пусті після обрізання
    if not first_name or not last_name:
        return "Invalid input"
    
    # Крок 3: Сформувати результат
    return f"{title} {first_name} {last_name}"
```

### Корисні методи рядків:
- `.strip()` - видаляє пробіли з початку та кінця
- `f"{variable}"` - f-string для форматування
- `not string` - перевіряє чи рядок пустий

### Приклади:
```python
print(format_user_name("John", "Doe"))                    # "Mr. John Doe"
print(format_user_name("Jane", "Smith", "Dr."))          # "Dr. Jane Smith"
print(format_user_name("  Bob  ", "  Wilson  "))         # "Mr. Bob Wilson"
print(format_user_name("", "Johnson"))                    # "Invalid input"
```

---

## 🔢 2. calculate_factorial - Підказки

### Рекурсивна структура:
```python
def calculate_factorial(n: int) -> int:
    # Крок 1: Перевірити чи n не від'ємне
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    
    # Крок 2: Базовий випадок рекурсії
    if n == 0 or n == 1:
        return 1
    
    # Крок 3: Рекурсивний виклик
    return n * calculate_factorial(n - 1)
```

### Про рекурсію:
- **Базовий випадок**: умова зупинки рекурсії (0! = 1, 1! = 1)
- **Рекурсивний випадок**: функція викликає саму себе з меншим аргументом
- **Важливо**: завжди переконайтеся, що рекурсія має кінець!

### Як працює факторіал:
```
5! = 5 * 4 * 3 * 2 * 1 = 120
4! = 4 * 3 * 2 * 1 = 24
3! = 3 * 2 * 1 = 6
2! = 2 * 1 = 2
1! = 1
0! = 1 (за визначенням)
```

### Приклади:
```python
print(calculate_factorial(5))    # 120
print(calculate_factorial(0))    # 1
# calculate_factorial(-1)        # ValueError
```

---

## � 3. filter_and_sum - Підказки

### Структура з *args:
```python
def filter_and_sum(*args, threshold: float = 0.0) -> float:
    # Крок 1: Ініціалізувати суму
    total = 0.0
    
    # Крок 2: Пройти по всіх аргументах
    for number in args:
        if number > threshold:
            total += number
    
    # Крок 3: Повернути як float
    return float(total)
```

### Альтернативний спосіб (з list comprehension):
```python
def filter_and_sum(*args, threshold: float = 0.0) -> float:
    return float(sum(num for num in args if num > threshold))
```

### Про *args:
- `*args` дозволяє передати довільну кількість позиційних аргументів
- Всередині функції `args` - це tuple
- Можна ітерувати: `for item in args`
- `threshold` - keyword-only parameter (після *args)

### Приклади використання:
```python
# Різні способи виклику:
print(filter_and_sum(1, 2, 3, 4, 5))                    # 15.0 (всі > 0.0)
print(filter_and_sum(-2, -1, 0, 1, 2, threshold=0.0))   # 3.0 (1 + 2)
print(filter_and_sum(1, 5, 10, threshold=8.0))          # 15.0 (5 + 10)
print(filter_and_sum())                                  # 0.0 (немає аргументів)

# З списком (треба розпакувати):
numbers = [1, 2, 3, 4, 5]
print(filter_and_sum(*numbers))  # 15.0
```

---

## 🧪 Тестування коду

### Запуск окремих тестів:
```bash
# Тестувати одну функцію:
python -m pytest test_main.py::test_calculate_statistics_normal_case -v

# Тестувати всі тести однієї функції:
python -m pytest test_main.py -k "calculate_statistics" -v
```

### Ручне тестування:
```python
# В терміналі або в окремому файлі:
from main import calculate_statistics

# Тестуйте різні випадки:
print("Тест 1:", calculate_statistics([1, 2, 3]))
print("Тест 2:", calculate_statistics([]))
print("Тест 3:", calculate_statistics([-1, -2, -3]))
```

### Дебагінг:
```python
def my_function(param):
    print(f"DEBUG: param = {param}")  # Додайте принти для дебагу
    result = param * 2
    print(f"DEBUG: result = {result}")
    return result
```

---

## 🚨 Поширені помилки

### 1. Забування про граничні випадки:
```python
# ❌ Погано:
def bad_function(numbers):
    return sum(numbers) / len(numbers)  # Помилка якщо numbers пустий!

# ✅ Добре:
def good_function(numbers):
    if not numbers:
        return 0.0
    return sum(numbers) / len(numbers)
```

### 2. Неправильна рекурсія:
```python
# ❌ Погано (нескінченна рекурсія):
def bad_factorial(n):
    return n * bad_factorial(n - 1)  # Немає базового випадку!

# ✅ Добре:
def good_factorial(n):
    if n <= 1:
        return 1  # Базовий випадок
    return n * good_factorial(n - 1)
```

### 3. Плутанина з *args:
```python
# ❌ Погано:
def bad_function(args):  # args - звичайний параметр
    for num in args:     # Треба передати список/tuple
        pass

# ✅ Добре:  
def good_function(*args):  # *args - змінна кількість аргументів
    for num in args:       # args автоматично tuple
        pass
```

### 4. Забування про типи:
```python
# ❌ Погано:
def bad_sum(*args):
    return sum(args)  # Може повернути int

# ✅ Добре:
def good_sum(*args):
    return float(sum(args))  # Завжди float
```

---

## 🎓 Корисні посилання

### Офіційна документація:
- [Python Functions](https://docs.python.org/3/tutorial/controlflow.html#defining-functions)
- [Built-in Functions](https://docs.python.org/3/library/functions.html)

### Додатково:
- [PEP 257 - Docstring Conventions](https://peps.python.org/pep-0257/)
- [Python Type Hints](https://docs.python.org/3/library/typing.html)

### Практика:
1. Спершу реалізуйте найпростішу функцію (`format_user_name`)
2. Вивчіть рекурсію на `calculate_factorial`
3. Завершіть складним `filter_and_sum`

**Удачі! 🚀**
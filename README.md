# Завдання 5: Functions у Python

## Опис завдання
Реалізуйте три функції, які демонструють ключові аспекти роботи з функціями у Pyth- Максимальний бал: **140 балів** (по 10 балів за кожен тест)

### 📊 Система оцінювання
| Функція | Тести | Бали |
|---------|-------|
| `format_user_name` | 5 тестів | 50 балів |
| `calculate_factorial` | 3 тести | 30 балів |
| `filter_and_sum` | 6 тестів | 60 балів |
| **Загалом** | **14 тестів** | **140 балів** | з параметрами за замовчуванням, рекурсивні функції з обробкою винятків, та функції з змінною кількістю аргументів (*args).

> **⚠️ ВАЖЛИВО**: Файл `main.py` містить лише шаблони функцій з підказками. Вам потрібно самостійно реалізувати логіку функцій згідно з вимогами нижче.

## Функції для реалізації

### 1. `format_user_name(first_name: str, last_name: str, title: str = "Mr.") -> str`
Форматує повне ім'я користувача з титулом.

**Вхідні параметри:**
- `first_name` (str): Ім'я користувача
- `last_name` (str): Прізвище користувача  
- `title` (str, optional): Титул, за замовчуванням "Mr."

**Повернене значення:**
- Відформатоване повне ім'я у форматі "Title First_name Last_name"
- "Invalid input" якщо first_name або last_name пусті (навіть після обрізання пробілів)

**Особливості:**
- Автоматично видаляє зайві пробіли з усіх параметрів
- Перевіряє валідність після обрізання пробілів

**Приклади:**
```python
result = format_user_name("John", "Doe")
print(result)  # "Mr. John Doe"

result = format_user_name("Jane", "Smith", "Dr.")
print(result)  # "Dr. Jane Smith"

result = format_user_name("  Alice  ", "  Johnson  ", "  Ms.  ")
print(result)  # "Ms. Alice Johnson"
```

### 2. `calculate_factorial(n: int) -> int`
Обчислює факторіал числа використовуючи рекурсію.

**Вхідні параметри:**
- `n` (int): Невід'ємне ціле число для обчислення факторіалу

**Повернене значення:**
- Факторіал числа n (int)

**Винятки:**
- `ValueError`: Якщо n від'ємне число з повідомленням "Factorial is not defined for negative numbers"

**Особливості:**
- Використовує рекурсивний підхід
- 0! = 1, 1! = 1

**Приклади:**
```python
result = calculate_factorial(5)
print(result)  # 120

result = calculate_factorial(0)
print(result)  # 1
```

### 3. `filter_and_sum(*args, threshold: float = 0.0) -> float`
Фільтрує числа більші за поріг та обчислює їх суму.

**Вхідні параметри:**
- `*args`: Довільна кількість чисел (int або float)
- `threshold` (float, optional): Поріг для фільтрації, за замовчуванням 0.0

**Повернене значення:**
- Сума всіх чисел, які більші за threshold (float)

**Особливості:**
- Використовує *args для прийняття довільної кількості аргументів
- Підтримує як int, так і float числа

**Приклади:**
```python
result = filter_and_sum(-5, 0, 3, 7, -2, 10)
print(result)  # 20.0 (3 + 7 + 10)

result = filter_and_sum(1, 5, 10, 15, 20, threshold=8.0)  
print(result)  # 45.0 (10 + 15 + 20)
```

## Тестові випадки
Функції тестуються для різних сценаріїв:
1. **Форматування**: титул за замовчуванням, власний титул, зайві пробіли, некоректні дані
2. **Факторіал**: базові випадки (0!, 1!), звичайні числа, від'ємні числа (виняток)
3. **Фільтрація**: поріг за замовчуванням, власний поріг, змішані типи, без аргументів

## 🚀 Як розпочати роботу

1. **Клонуйте репозиторій** (або отримайте його через GitHub Classroom)
2. **Відкрийте файл `main.py`** - там ви побачите шаблони функцій з TODO коментарями
3. **Прочитайте файл `STUDENT_HINTS.md`** для детальних підказок та прикладів
4. **Реалізуйте всі три функції** згідно з вимогами
5. **Тестуйте свій код** за допомогою команд нижче

## 🧪 Запуск тестів

### Встановлення залежностей:
```bash
pip install -r requirements.txt
```

### Локальне тестування:
```bash
# Запуск всіх тестів
python -m pytest test_main.py -v

# Запуск тестів для конкретної функції
python -m pytest test_main.py -k "test_format_user_name" -v
python -m pytest test_main.py -k "test_calculate_factorial" -v
python -m pytest test_main.py -k "test_filter_and_sum" -v

# Тестування вручну
python -c "from main import format_user_name; print(format_user_name('John', 'Doe'))"
```

### 🔧 Вирішення проблем з Python

#### Якщо команда `python` не працює:

**Windows:**
```powershell
# Спробуйте ці варіанти по черзі:
python3 -m pytest test_main.py -v
py -m pytest test_main.py -v

# Або повний шлях до Windows Store Python:
C:\Users\%USERNAME%\AppData\Local\Microsoft\WindowsApps\python.exe -m pytest test_main.py -v
```

**macOS/Linux:**
```bash
# Спробуйте ці варіанти:
python3 -m pytest test_main.py -v
python3.11 -m pytest test_main.py -v
python3.12 -m pytest test_main.py -v
```

#### Якщо pytest не знайдено:
```bash
# Встановіть pytest для правильної версії Python:
python -m pip install pytest
# або
python3 -m pip install pytest
# або для Windows Store Python:
C:\Users\%USERNAME%\AppData\Local\Microsoft\WindowsApps\python.exe -m pip install pytest
```

#### Перевірка версії Python:
```bash
python --version
python3 --version
# Переконайтеся, що у вас Python 3.7 або новіший
```

> **💡 Підказка**: Спочатку всі тести будуть провальними, поки ви не реалізуєте функції!

## GitHub Classroom Autograding
Цей репозиторій повністю налаштований для автоматичного оцінювання через GitHub Classroom.

### 🤖 Автоматична перевірка
- При кожному `push` автоматично запускається GitHub Actions workflow
- Виконуються всі тести з `test_main.py`
- Результати відображаються в GitHub Classroom
- Максимальний бал: **140 балів** (по 10 балів за кожен тест)

### 📊 Система оцінювання
| Функція | Тести | Бали |
|---------|-------|------|
| `calculate_statistics` | 4 тести | 40 балів |
| `format_user_name` | 5 тестів | 50 балів |
| `calculate_factorial` | 3 тести | 30 балів |
| `analyze_text` | 4 тести | 40 балів |
| `filter_and_sum` | 6 тестів | 60 балів |
| **Загалом** | **22 тести** | **220 балів** |

### Детальний розклад тестів:
#### format_user_name (50 балів):
- ✅ Титул за замовчуванням (10 балів)
- ✅ Власний титул (10 балів)
- ✅ Зайві пробіли (10 балів)
- ✅ Порожні дані (10 балів)
- ✅ Тільки пробіли (10 балів)

#### calculate_factorial (30 балів):
- ✅ Базові випадки (0!, 1!) (10 балів)
- ✅ Звичайні числа (10 балів)
- ✅ Від'ємні числа (виняток) (10 балів)

#### filter_and_sum (60 балів):
- ✅ Поріг за замовчуванням (10 балів)
- ✅ Власний поріг (10 балів)
- ✅ Без аргументів (10 балів)
- ✅ Всі менше порогу (10 балів)
- ✅ Змішані типи (10 балів)
- ✅ Від'ємний поріг (10 балів)

### 🚀 Workflow Status
[![GitHub Classroom Workflow](https://github.com/VitaliiTn/python-basics-task-5/actions/workflows/autograding.yml/badge.svg)](https://github.com/VitaliiTn/python-basics-task-5/actions/workflows/autograding.yml)

> **Примітка**: Цей badge показує поточний статус автоматичних тестів.

## � Поширені помилки та їх вирішення

### "No module named pytest"
**Проблема:** pytest не встановлений або встановлений для іншої версії Python.
```bash
# Вирішення:
python -m pip install pytest
# або
python3 -m pip install pytest
```

### "python: command not found" (macOS/Linux)
**Проблема:** Python не доданий до PATH або встановлений як python3.
```bash
# Вирішення:
python3 -m pytest test_main.py -v
# або встановіть alias:
alias python=python3
```

### Проблеми з кодуванням в Windows
**Проблема:** Помилки з українськими символами в тестах.
```bash
# Вирішення: використовуйте UTF-8 кодування
chcp 65001
python -m pytest test_main.py -v
```

### "AssertionError: assert None == 'expected'"
**Проблема:** Функція повертає None замість очікуваного значення.
**Вирішення:** Перевірте, чи ви використовуєте `return` замість `print`, та чи не залишили `pass` в кінці функції.

### Рекурсивна функція не працює
**Проблема:** "maximum recursion depth exceeded".
**Вирішення:** Перевірте базовий випадок рекурсії та чи правильно зменшуєте параметр.

## �📚 Корисні посилання
- [Python Functions Documentation](https://docs.python.org/3/tutorial/controlflow.html#defining-functions)
- [Python Function Theory](https://pythonbook.org/ch05_function/notes/function/)
- [PEP 257 - Docstring Conventions](https://peps.python.org/pep-0257/)
- [Python Testing with pytest](https://pytest.org/)
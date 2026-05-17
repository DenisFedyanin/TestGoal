# TestGoal — FizzBuzz

Маленький учебный проект на Python: классический FizzBuzz + CLI + тесты.

## Структура

```
fizzbuzz.py            # функция fizzbuzz(n) и CLI
tests/test_fizzbuzz.py # pytest-кейсы
```

## Запуск CLI

```bash
python fizzbuzz.py 15
# FizzBuzz

python fizzbuzz.py 7
# 7
```

Допустимый диапазон: целые числа от 1 до 100. На ошибочный ввод
скрипт печатает сообщение в stderr и завершается с ненулевым кодом.

## Тестирование

```bash
pip install pytest      # если pytest ещё не установлен
pytest -v
```

Покрывает: типичные значения, границы (1, 3, 5, 15, 99, 100),
выход за диапазон (`ValueError`), неверные типы (`TypeError`)
и CLI (успех + ошибочный аргумент).

from functools import partial


# Уровень 1. Передаём ключ, значение и список по очереди.
def filter_by(key):
    return lambda value: lambda items: [item for item in items if item[key] == value]


# Уровень 2. Фиксируем ключ и вызываем первый шаг каррированной функции.
filter_by_category = partial(filter_by, "category")()


# Уровень 3. Создаём условие для отбора чисел больше порога.
def greater_than(threshold):
    return lambda x: x > threshold


if __name__ == "__main__":
    products = [
        {"name": "Яблоко", "category": "Фрукты", "price": 100},
        {"name": "Морковь", "category": "Овощи", "price": 60},
        {"name": "Груша", "category": "Фрукты", "price": 120},
    ]
    numbers = [3, 5, 8, 10, 12]

    print("Товары по цене 100:", filter_by("price")(100)(products))
    print("Фрукты:", filter_by_category("Фрукты")(products))
    print("Числа больше 5:", list(filter(greater_than(5), numbers)))

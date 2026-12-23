from functools import reduce


students = [
    {"name": "Анна", "age": 20, "grade": 4.5},
    {"name": "Борис", "age": 22, "grade": 3.8},
    {"name": "Виктор", "age": 19, "grade": 4.2},
    {"name": "Галина", "age": 21, "grade": 4.9},
    {"name": "Дмитрий", "age": 23, "grade": 3.5},
]


# Уровень 1. Форматируем данные одного студента.
def format_student(student):
    return f"Имя: {student['name']}, Оценка: {student['grade']}"


# Уровень 2. Каррирование: сначала передаём порог, затем студента.
def grade_above(threshold):
    return lambda student: student["grade"] > threshold


# Уровень 3. За один проход считаем сумму возрастов и число студентов.
def average_age(students):
    total, count = reduce(
        lambda acc, student: (acc[0] + student["age"], acc[1] + 1),
        students,
        (0, 0),
    )
    return total / count if count else None


if __name__ == "__main__":
    # map и filter откладывают обработку до перебора элементов.
    descriptions = map(format_student, students)
    selected = filter(grade_above(4.0), students)

    print("Уровень 1:", list(descriptions))

    # Сохраняем результат фильтрации для вывода и расчёта среднего возраста.
    selected_students = list(selected)
    print("Уровень 2:", ", ".join(s["name"] for s in selected_students))
    print("Уровень 3. Средний возраст:", average_age(selected_students))

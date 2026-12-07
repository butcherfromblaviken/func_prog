(
    lambda csv, StringIO: (
        lambda parse_csv, compute_revenue, top_item: (
            print(
                "Данные продаж:",
                parse_csv("item,quantity,price\nApple,2,10\nPear,3,5"),
            ),
            print(
                "Общая выручка:",
                compute_revenue(
                    parse_csv("item,quantity,price\nApple,2,10\nPear,3,5")
                ),
            ),
            print(
                "Строка с максимальной выручкой:",
                top_item(
                    parse_csv("item,quantity,price\nApple,2,10\nPear,3,5")
                ),
            ),
        )                                                          
    )(
        # Уровень 1: Парсинг CSV.
        lambda data: list(csv.DictReader(StringIO(data, newline=""))),
        # Уровень 2: Вычисление общей выручки.
        lambda rows: sum(
            map(
                lambda row: float(row.get("quantity", 0)) * float(row.get("price", 0)),
                rows,
            ),
            0.0,
        ),
        # Уровень 3: Поиск строки с максимальной выручкой.
        lambda rows: max(
            rows,
            key=lambda row: float(row.get("quantity", 0)) * float(row.get("price", 0)),
            default=None,
        ),
    )
)(__import__("csv"), __import__("io").StringIO)

orders = [
    {"id": 1, "total": 1500},
    {"id": 2, "total": 2300},
    {"id": 3, "total": 0},
]


# Уровень 1. Встроенный map вызовет эту функцию при переборе заказов.
def get_total(order):
    return order["total"]


# Уровень 2. Храним готовое значение или отложенное вычисление.
class OptionalBox:
    def __init__(self, value=None, *, compute=None):
        self._value = value
        self._compute = compute

    def map(self, func):
        def apply():
            value = self.get()
            return func(value) if value is not None else None

        # Передаём саму функцию, чтобы выполнить её позже.
        return OptionalBox(compute=apply)

    def get(self):
        # При первом запросе вычисляем и запоминаем результат.
        if self._compute is not None:
            self._value = self._compute()
            self._compute = None
        return self._value


# Уровень 3. Каррирование: сначала передаём id, затем список заказов.
def find_order_by_id(order_id):
    def find(items):
        matches = (order for order in items if order["id"] == order_id)
        return next(matches, None)

    return find


if __name__ == "__main__":
    totals = map(get_total, orders)
    print("Уровень 1. Суммы заказов:", list(totals))

    order_box = OptionalBox(orders[0])
    print("Уровень 2. Сумма первого заказа:", order_box.map(get_total).get())

    orders_box = OptionalBox(orders)
    found = orders_box.map(find_order_by_id(2))
    missing = orders_box.map(find_order_by_id(99))

    # Поиск начнётся только при вызове get().
    print("Уровень 3. Заказ с id 2:", found.get())
    print("Заказ с id 99:", missing.get())
    print("Сумма отсутствующего заказа:", missing.map(get_total).get())

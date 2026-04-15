# 1. Рекурсивная функция для вычисления факториала
def factorial(n):
    """
    Вычисляет факториал числа n рекурсивно.
    Факториал 0 и 1 равен 1.
    """
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)


# 2. Рекурсивная функция для вычисления суммы элементов списка
def sum_list(lst):
    """
    Рекурсивно вычисляет сумму всех элементов в списке.
    Базовый случай: пустой список возвращает 0.
    """
    if not lst:
        return 0
    return lst[0] + sum_list(lst[1:])


# 3. Рекурсивная функция для бинарного поиска
def binary_search(arr, target, left=0, right=None):
    """
    Рекурсивный бинарный поиск элемента target в отсортированном списке arr.
    Возвращает индекс элемента или -1, если элемент не найден.
    """
    if right is None:
        right = len(arr) - 1

    # Базовый случай: элемент не найден
    if left > right:
        return -1

    mid = (left + right) // 2

    if arr[mid] == target:
        return mid
    elif arr[mid] > target:
        return binary_search(arr, target, left, mid - 1)
    else:
        return binary_search(arr, target, mid + 1, right)


# 4. Класс Stack с основными операциями
class Stack:
    """
    Класс, реализующий стек (LIFO - Last In, First Out).
    Поддерживает операции: push, pop, is_empty, peek.
    """

    def __init__(self):
        self.items = []

    def push(self, item):
        """Добавляет элемент на вершину стека."""
        self.items.append(item)

    def pop(self):
        """Удаляет и возвращает элемент с вершины стека.
        Если стек пуст, вызывает исключение."""
        if not self.is_empty():
            return self.items.pop()
        raise IndexError("pop from empty stack")

    def is_empty(self):
        """Проверяет, пуст ли стек."""
        return len(self.items) == 0

    def peek(self):
        """Возвращает элемент с вершины стека, не удаляя его.
        Если стек пуст, вызывает исключение."""
        if not self.is_empty():
            return self.items[-1]
        raise IndexError("peek from empty stack")


# --- Примеры использования ---
if __name__ == "__main__":
    print("--- Факториал ---")
    print(f"Факториал 5: {factorial(5)}")  # 120

    print("\n--- Сумма списка ---")
    numbers = [1, 2, 3, 4, 5]
    print(f"Сумма {numbers}: {sum_list(numbers)}")  # 15

    print("\n--- Бинарный поиск ---")
    sorted_list = [10, 20, 30, 40, 50]
    target = 30
    index = binary_search(sorted_list, target)
    print(f"Индекс {target} в {sorted_list}: {index}") # 2

    print("\n--- Стек ---")
    stack = Stack()
    stack.push(1)
    stack.push(2)
    stack.push(3)

    print(f"Верхний элемент: {stack.peek()}") # 3
    print(f"Стек пуст? {stack.is_empty()}")   # False

    while not stack.is_empty():
        print(f"Извлечено: {stack.pop()}")

    print(f"Стек пуст? {stack.is_empty()}")   # True
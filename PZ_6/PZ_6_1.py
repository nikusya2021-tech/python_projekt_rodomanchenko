# Вариант 28. Задание 1.
# Дан список A размера N. Найти максимальный элемент среди
# элементов с нечётными номерами: A1, A3, A5, ...

import random

n = int(input('Введите размер списка: '))
if n > 0:
    a = []
    for i in range(n):
        a.append(random.randint(0, 100))
    print('Исходный список:', a)

    maximum = a[0]
    for i in range(0, n, 2):
        if a[i] > maximum:
            maximum = a[i]
    print('Максимальный элемент:', maximum)
else:
    print('Размер списка должен быть положительным.')

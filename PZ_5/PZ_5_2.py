# Вариант 28. Задание 2.
# С помощью функции AddLeftDigit добавить к положительному числу K
# слева цифры D1 и D2 последовательно, выводя каждый результат.


def add_left_digit(d, k):
    t = k
    p = 1
    while t > 0:
        t //= 10
        p *= 10
    return d * p + k


try:
    k = int(input('Введите K: '))
    d1 = int(input('Введите D1: '))
    d2 = int(input('Введите D2: '))
    if k > 0 and 1 <= d1 <= 9 and 1 <= d2 <= 9:
        k = add_left_digit(d1, k)
        print('После добавления D1:', k)
        k = add_left_digit(d2, k)
        print('После добавления D2:', k)
    else:
        print('K должно быть положительным, D1 и D2 — от 1 до 9.')
except ValueError:
    print('Введите целые числа.')

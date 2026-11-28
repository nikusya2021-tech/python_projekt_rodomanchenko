# Вариант 28. Задание 1.
# Определить, сколько раз нужно вычесть из числа сумму его цифр,
# чтобы получить нуль.


def count_steps(n):
    count = 0
    while n > 0:
        k = n
        digit_sum = 0
        while k > 0:
            digit_sum += k % 10
            k //= 10
        n -= digit_sum
        count += 1
    return count


try:
    n = int(input('Введите неотрицательное целое число: '))
    if n >= 0:
        print('Количество действий:', count_steps(n))
    else:
        print('Число должно быть неотрицательным.')
except ValueError:
    print('Введите целое число.')

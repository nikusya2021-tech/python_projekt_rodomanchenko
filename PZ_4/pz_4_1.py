#вариант 28: Дано целое число N (> 0). Найти сумму N^2 + (N+1)^2 + ... + (2N)^2.

while True:
    try:
        n = int(input("Введите целое число N (> 0): "))
        if n > 0:
            break
        print("Число должно быть больше 0!")
    except ValueError:
        print("Неправильно ввели!")

s = 0
i = n
while i <= 2 * n:
    s += i ** 2
    i += 1

print("Сумма =", s)


# Вариант 28. Задание 3.
# Дано N точек (N > 2). Найти минимальный периметр треугольника
# из трёх различных точек и вывести их в исходном порядке.
# Координаты x и y хранить в двух отдельных списках.


def distance(x1, y1, x2, y2):
    return ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5


n = int(input('Введите количество точек: '))
if n > 2:
    x = []
    y = []
    for i in range(n):
        print('Точка', i + 1)
        x.append(float(input('x: ')))
        y.append(float(input('y: ')))
    print('Список абсцисс:', x)
    print('Список ординат:', y)

    minimum = (distance(x[0], y[0], x[1], y[1])
               + distance(x[1], y[1], x[2], y[2])
               + distance(x[2], y[2], x[0], y[0]))
    a, b, c = 0, 1, 2
    # Перебираем все тройки точек без повторения индексов.
    for i in range(n - 2):
        for j in range(i + 1, n - 1):
            for k in range(j + 1, n):
                p = (distance(x[i], y[i], x[j], y[j])
                     + distance(x[j], y[j], x[k], y[k])
                     + distance(x[k], y[k], x[i], y[i]))
                if p < minimum:
                    minimum = p
                    a, b, c = i, j, k

    print('Минимальный периметр:', minimum)
    print('Абсциссы вершин:', [x[a], x[b], x[c]])
    print('Ординаты вершин:', [y[a], y[b], y[c]])
else:
    print('Количество точек должно быть больше двух.')

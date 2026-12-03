# Модуль в функциональном стиле: без циклов for/while, без изменения входных данных
# и без глобальных переменных. Используются чистые функции, рекурсия, filter, map и reduce.
from functools import reduce
from typing import List


def este_patrat_perfect(x: int) -> bool:
    """Чистая функция: проверяет, является ли натуральное число x полным квадратом."""
    # Натуральные числа начинаются с 1.
    if x < 1:
        return False
    # Приближенный корень с проверкой соседних целых защищает от погрешности float.
    root = int(x ** 0.5)
    return any(k * k == x for k in (root - 1, root, root + 1))


def putere(x: float, n: int) -> float:
    """Чистая рекурсивная функция вычисления x^n для n >= 0 без циклов и '**'."""
    # Отрицательные показатели не входят в условие n in N (включая 0).
    if n < 0:
        raise ValueError("Показатель степени n должен быть неотрицательным целым числом.")
    # Базовый случай рекурсии: любое число в нулевой степени равно 1.
    if n == 0:
        return 1.0
    # Рекурсивный шаг сводит задачу к вычислению степени n - 1.
    return x * putere(x, n - 1)


def suma_inverselor_patrate(numere: List[int]) -> float:
    """Вычисляет сумму 1/x для полных квадратов из numere через filter, map и reduce."""
    # 1. Оставляем только полные квадраты из исходного списка.
    patrate = filter(este_patrat_perfect, numere)
    # 2. Преобразуем каждый отобранный квадрат x в его обратную величину 1/x.
    inverse = map(lambda x: 1.0 / x, patrate)
    # 3. Сворачиваем последовательность в одно число — сумму (начальный аккумулятор 0.0).
    return reduce(lambda acc, val: acc + val, inverse, 0.0)


def main() -> None:
    # Формируем исходный список натуральных чисел [1..20] и не изменяем его далее.
    n_max = 20
    numere = list(range(1, n_max + 1))

    rezultat_suma = suma_inverselor_patrate(numere)
    print(f"Список [1..{n_max}]: {numere}")
    print(f"Сумма обратных значений полных квадратов: {rezultat_suma:.6f}")
    print(f"putere(2, 5) = {putere(2, 5)}")
    print(f"putere(3, 0) = {putere(3, 0)}")


if __name__ == "__main__":
    main()
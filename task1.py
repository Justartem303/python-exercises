from math import isqrt


def find_three_squares(n):
    """Ищет натуральные x <= y <= z, что n = x^2 + y^2 + z^2.
    Возвращает кортеж (x, y, z) или None, если представить нельзя."""
    x = 1
    while 3 * x * x <= n:              # x — наименьшее, значит 3*x^2 <= n
        y = x
        while x * x + 2 * y * y <= n:  # y <= z, значит x^2 + 2*y^2 <= n
            rest = n - x * x - y * y
            z = isqrt(rest)            # целая часть корня
            if z * z == rest:          # rest — точный квадрат, z >= y гарантировано условием цикла
                return x, y, z
            y += 1
        x += 1
    return None


def main():
    n = int(input("Введите натуральное число n: "))
    if n < 1:
        print("n должно быть натуральным числом (n >= 1).")
        return

    result = find_three_squares(n)
    if result is None:
        print(f"Число {n} нельзя представить в виде суммы трёх квадратов натуральных чисел.")
    else:
        x, y, z = result
        print(f"Можно: {n} = {x}^2 + {y}^2 + {z}^2 = {x*x} + {y*y} + {z*z}")


if __name__ == "__main__":
    main()

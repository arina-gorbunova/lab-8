"""Основная программа с меню через match-case."""
from geometry import circle_area, rectangle_area, triangle_area
from stepen import power_recursive, power_iterative, compare_power


def menu():
    while True:
        print("\n=== МЕНЮ ===")
        print("1. Площадь круга")
        print("2. Площадь прямоугольника")
        print("3. Площадь треугольника")
        print("4. Возведение в степень (рекурсивно)")
        print("5. Возведение в степень (итеративно)")
        print("6. Сравнить производительность")
        print("0. Выход")

        choice = input("Выберите пункт: ").strip()

        match choice:
            case "1":
                r = float(input("Радиус: "))
                custom = input("Использовать своё pi? (y/n): ").strip().lower()
                if custom == "y":
                    pi_val = float(input("Значение pi: "))
                    print(f"Площадь круга: {circle_area(r, pi_val):.4f}")
                else:
                    print(f"Площадь круга: {circle_area(r):.4f}")

            case "2":
                a = float(input("Длина: "))
                b = float(input("Ширина: "))
                print(f"Площадь прямоугольника: {rectangle_area(a, b):.4f}")

            case "3":
                b = float(input("Основание: "))
                h = float(input("Высота: "))
                print(f"Площадь треугольника: {triangle_area(b, h):.4f}")

            case "4":
                base = float(input("Основание: "))
                exp = int(input("Степень: "))
                print(f"Результат: {power_recursive(base, exp)}")

            case "5":
                base = float(input("Основание: "))
                exp = int(input("Степень: "))
                print(f"Результат: {power_iterative(base, exp)}")

            case "6":
                base = float(input("Основание: "))
                exp = int(input("Степень: "))
                res = compare_power(base, exp)
                print("\n--- Сравнение ---")
                for name, (val, t) in res.items():
                    print(f"{name:12s}: результат={val}, время={t:.8f} с")

            case "0":
                print("Выход.")
                break

            case _:
                print("Неверный выбор.")


if __name__ == "__main__":
    menu()

# рекурсивная версия
def factorial(num: int) -> int:
    if num <= 1:
        return 1
    return num * factorial(num - 1)

# итеративная версия
def factorial_iter(num: int) -> int:
    fact = 1
    for i in range(2, num + 1):
        fact *= i
    return fact

print(f"Факториал от 5 равен: {factorial(5)}")
print(f"Факториал от 5 равен (итератиавня версия): {factorial_iter(5)}")
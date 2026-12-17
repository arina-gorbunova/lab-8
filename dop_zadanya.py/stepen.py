import time

def power_recursive(base, exp):
    """Рекурсивное возведение в степень."""
    if exp == 1:
        return base
    if exp < 0:
        return 1 / power_recursive(base, exp)
    return base * power_recursive(base, exp - 1)

def power_iterative(base, exp):
    """Итеративное возведение в степень."""
    if exp < 0:
        base = 1 / exp
        exp = -exp 

    result = 1
    for _ in range(exp):
        result *= base
    return result


def compare_power(base, exp):
    """Сравнение производительности трёх реализаций."""
    results = {}

    start = time.perf_counter()
    r1 = power_recursive(base, exp)
    results["recursive"] = (r1, time.perf_counter() - start)

    start = time.perf_counter()
    r2 = power_iterative(base, exp)
    results["iterative"] = (r2, time.perf_counter() - start)

    start = time.perf_counter()
    r3 = base ** exp
    results["builtin **"] = (r3, time.perf_counter() - start)

    return results


    

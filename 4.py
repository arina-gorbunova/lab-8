def sum_num(num: int) -> int:
    """Сумма цифр числа."""
    if num < 10:
        return num
    return num % 10 + sum_num(num // 10)
    
def revers_str(s: str) -> str:
    """Поворот строки."""
    if len(s) <= 1:
        return s
    return revers_str(s[1:]) + s[0]

def palindrome(s: str) -> bool:
    """Проверка палиндрома."""
    if len(s) <= 1:
        return True
    if s[0] != s[-1]:
        return False
    return palindrome(s[1:-1])

def binary_search(arr, target, low=0, high=None):
    """Бинарный поиск."""
    if high is None:
        high = len(arr) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search(arr, target, mid + 1, high)
    else:
        return binary_search(arr, target, low, mid - 1)


print(sum_num(12345))
print(revers_str("Привет"))
print(palindrome("racecar"))
print(binary_search([1, 2, 3, 4, 5], 3))
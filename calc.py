def calculate(a, b, operation):
    result = None

    if operation == '+':
        result = a + b
    elif operation == '-':
        result = a - b
    elif operation == '*':
        result = a * b
    elif operation == '/':
        if b != 0:
            result = a / b
        else:
            print("Ошибка: Деление на ноль!")
            return
    elif operation == '^':  # <--- НОВОЕ
        result = a ** b  # <--- НОВОЕ
    else:
        print("Неизвестная операция")
        return

    return result


print(f"2 в степени 3 = {calculate(2, 3, '^')}")
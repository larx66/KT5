def calculate_simple_interest(principal, rate, time):
    if principal < 0 or rate < 0 or time < 0:
        raise ValueError("Аргументы должны быть неотрицательными")

    return principal * rate * time / 100


def calculate_compound_interest(principal, rate, time, n=1):
    if principal < 0 or rate < 0 or time < 0:
        raise ValueError("Аргументы должны быть неотрицательными")

    if not isinstance(n, int) or n <= 0:
        raise ValueError("n должно быть положительным целым числом")

    return principal * (1 + rate / (100 * n)) ** (n * time)


def calculate_tax(amount, tax_rate):
    if tax_rate < 0 or tax_rate > 100:
        raise ValueError("Налог должен быть от 0 до 100")

    if amount < 0:
        raise ValueError("Сумма не может быть отрицательной")

    return amount * tax_rate / 100
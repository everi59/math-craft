import random
import math
from fractions import Fraction


def resolve_params(param_string: str) -> dict:
    """Преобразует строку параметров в словарь значений."""
    safe_globals = {
        "randint": random.randint,
        "random": random.random,
        "math": math,
        "sqrt": math.sqrt,
        "pi": math.pi,
        "__builtins__": {},  # запрещаем встроенные функции
        "Fraction": Fraction
    }

    context = {}
    lines = param_string.replace(";", "\n").split("\n")

    for line in lines:
        line = line.strip()
        if not line:
            continue

        if "=" not in line:
            raise ValueError(f"Некорректная строка параметра: {line}")

        left, right = line.split("=", 1)
        left = left.strip()
        right = right.strip()

        value = eval(right, safe_globals, context)
        context[left] = value

    return context


def apply_params_to_formula(formula: str, param_string: str) -> str:
    """
    Принимает шаблон формулы и строку параметров.
    Возвращает формулу, где переменные заменены на вычисленные значения.
    """

    # 1. вычисляем параметры
    values = resolve_params(param_string)

    # 2. заменяем @ch(a) → @ch(7), @ch(b) → @ch(49)
    result = formula
    for key, val in values.items():
        result = result.replace(f"@ch({key})", f"@ch({val})")

    return result

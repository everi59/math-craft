import random
import math
from fractions import Fraction
import sympy as sp
import matplotlib.pyplot as plt
from matplotlib import rc
from string import Template
import io
from fastapi.responses import StreamingResponse
from sqlalchemy import func

from app.database.session import SessionLocal
from app.models.user import CombinationTemplate, Formula


def resolve_params(param_string: str) -> dict:
    """Преобразует строку параметров в словарь значений."""
    safe_globals = {
        "randint": random.randint,
        "random": random.random,
        "math": math,
        "sqrt": math.sqrt,
        "pi": math.pi,
        "__builtins__": {},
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

    values = resolve_params(param_string)

    result = formula
    for key, val in values.items():
        result = result.replace(f"@ch({key})", f"@ch({val})")

    return result


def generate_expression(n: int = 2):
    db = SessionLocal()
    try:
        all_templates = db.query(CombinationTemplate).filter(CombinationTemplate.n_blocks == n).all()
        if not all_templates:
            raise ValueError(f"Нет шаблонов для n_blocks={n}")

        template_obj = random.choice(all_templates)
        pattern = template_obj.template

        # Получаем n формул
        formulas = db.query(Formula).order_by(func.random()).limit(n).all()
        if len(formulas) < n:
            raise ValueError(f"Недостаточно формул в базе (нужно {n}, найдено {len(formulas)})")

        # Подставляем формулы в шаблон
        mapping = {
            f"{{{i+1}}}": apply_params_to_formula(formula=formulas[i].formula, param_string=formulas[i].params)
            for i in range(n)
        }

        expression = pattern
        for key, val in mapping.items():
            expression = expression.replace(key, val)

        return expression

    finally:
        db.close()



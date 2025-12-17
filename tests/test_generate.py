import random
import math
from sqlalchemy import create_engine
from sqlalchemy.sql.expression import func
from sqlalchemy.orm import sessionmaker
from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.ext.declarative import declarative_base
from fractions import Fraction


Base = declarative_base()
engine = create_engine("sqlite:///./math-craft.db", echo=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


class Formula(Base):
    __tablename__ = "formulas"

    id = Column(Integer, primary_key=True, index=True)
    formula = Column(Text, nullable=False)
    result = Column(String(255), nullable=True)
    params = Column(Text, nullable=True)


class CombinationTemplate(Base):
    __tablename__ = "combination_templates"

    id = Column(Integer, primary_key=True, index=True)
    n_blocks = Column(Integer, nullable=False)
    template = Column(String, nullable=False)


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


def generate_expression(n=2):
    db = SessionLocal()

    all_templates = db.query(CombinationTemplate).filter(CombinationTemplate.n_blocks == n).all()
    if not all_templates:
        raise ValueError("Нет шаблонов сочетаний в базе combination_templates")

    template_obj = random.choice(all_templates)
    pattern = template_obj.template
    print(pattern)

    formulas = db.query(Formula).order_by(func.random()).limit(n).all()
    if len(formulas) < n:
        raise ValueError(f"Недостаточно формул в базе для n_blocks={n}")

    mapping = {f"{{{i+1}}}": apply_params_to_formula(formula=formulas[i].formula, param_string=formulas[i].params)
               for i in range(n)}

    expression = pattern
    for key, val in mapping.items():
        expression = expression.replace(key, val)

    db.close()
    return expression

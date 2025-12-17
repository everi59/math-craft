from app.database.session import SessionLocal
from app.models.user import Formula  # или из того модуля, где у тебя модель Formula

db = SessionLocal()

formulas = [
    # # Тригонометрические
    # ("@-(@*(@cos(@/(@*(@ch(a), @ch(pi)), @ch(d))), @cos(@/(@*(@ch(b), @ch(pi)), @ch(d)))), @*(@sin(@/(@*(@ch(a), @ch(pi)), @ch(d))), @sin(@/(@*(@ch(b), @ch(pi)), @ch(d)))))",
    #  "cos(pi * e)",
    #  ""),
    # ("@+(@*(@sin(@/(@*(@ch(a), @ch(pi)), @ch(d))), @cos(@/(@*(@ch(b), @ch(pi)), @ch(d)))), @*(@cos(@/(@*(@ch(a), @ch(pi)), @ch(d))), @sin(@/(@*(@ch(b), @ch(pi)), @ch(d)))))",
    #  "sin(pi * e)",
    #  ""),
    # ("@/(@+(@tg(@/(@*(@ch(a), @ch(pi)), @ch(d))), @tg(@/(@*(@ch(b), @ch(pi)), @ch(d)))), @-(@ch(1), @*(@tg(@/(@*(@ch(a), @ch(pi)), @ch(d))), @tg(@/(@*(@ch(b), @ch(pi)), @ch(d))))))",
    #  "tg(pi * e)",
    #  ""),
    #
    # # Логарифмы
    # ("@+(@log(@ch(10), @ch(a)), @log(@ch(10), @ch(b)))",
    #  "log(10, a*b)",
    #  ""),
    # ("@-(@log(@ch(2), @pw(@ch(a), @ch(c))), @log(@ch(2), @pw(@ch(b), @ch(c))))",
    #  "log(2, (a/b)^c)",
    #  ""),
    # ("@/(@*(@ch(k), @log(@ch(e), @pw(@ch(a), @ch(n)))), @ch(n))",
    #  "k * log(e, a)",
    #  ""),

    # Алгебра / экспоненты
    ("@/(@-(@pw(@ch(x), @ch(2)), @ch(a)), @-(@ch(x), @ch(b)))",
     "x + b",
     "a=1;b=1"),
    ("@/(@-(@pw(@ch(x), @ch(3)), @ch(a)), @-(@ch(x), @ch(b)))",
     "x^2 + 2x + 4",
     "a=1;b=1"),
    ("@/(@*(@exp(@ch(a)), @exp(@ch(b))), @exp(@+(@ch(a), @ch(b))))",
     "1",
     "a=1;b=1"),
    ("@+(@*(@ch(2), @pw(@ch(a), @ch(2))), @*(@ch(3), @pw(@ch(a), @ch(2))))",
     "5*a^2",
     "a=1"),
    ("@-(@pw(@ch(a), @ch(3)), @*(@ch(3), @pw(@ch(a), @ch(2))))",
     "a^2*(a−3)",
     "a=1"),
    # ("@/(@*(@ch(2), @pw(@ch(b), @ch(3))), @*(@ch(b), @ch(b)))",
    #  "2*b",
    #  ""),
    # ("@-(@exp(@ch(0)), @ch(1))",
    #  "0",
    #  ""),
    # ("@+(@log(@ch(a), @ch(b)), @log(@ch(a), @ch(a)))",
    #  "3",
    #  ""),
]

for formula, result, params in formulas:
    db.add(Formula(formula=formula, result=result, params=params))

db.commit()
db.close()

print("✅ Formulas successfully added.")
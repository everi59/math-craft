from app.database.session import SessionLocal
from app.models.user import Formula

db = SessionLocal()

formulas = [("@-(@*(@cos(@/(@*(@ch(a), @ch(pi)), @ch(d))), @cos(@/(@*(@ch(b), @ch(pi)), @ch(d)))), @*(@sin(@/(@*(@ch(a), @ch(pi)), @ch(d))), @sin(@/(@*(@ch(b), @ch(pi)), @ch(d)))))",
            "cos(pi * e)",
            "c=randint(3,15);a=randint(2, c-1);b=c-a;e=Fraction(1, 3);d=c*e"),
            ("@+(@ch(a), @ch(b))", "a+a**2", "a=randint(1,10);b=a**2"),
            ("@+(@ch(a), @ch(b))", "a+a**2", "a=randint(1,10);b=a**2"),
            ("@+(@ch(a), @ch(b))", "a+a**2", "a=randint(1,10);b=a**2"),
            ("@+(@ch(a), @ch(b))", "a+a**2", "a=randint(1,10);b=a**2")]

for formula, result, params in formulas:
    db.add(Formula(formula=formula, result=result, params=params))

db.commit()
db.close()

print("✅ Formulas successfully added.")
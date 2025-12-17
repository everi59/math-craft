from app.database.session import SessionLocal
from app.models.user import Formula

db = SessionLocal()

formulas = [
    ("@/(@-(@pw(@ch(x), @ch(2)), @ch(a)), @-(@ch(x), @ch(b)))", "x + b", "b=randint(1,9);a=b*b"),
    ("@/(@-(@pw(@ch(x), @ch(3)), @ch(a)), @-(@ch(x), @ch(b)))", "x^2 + b*x + b^2", "b=randint(1,6);a=b*b*b"),
    ("@/(@-(@pw(@ch(a), @ch(2)), @pw(@ch(b), @ch(2))), @-(@ch(a), @ch(b)))", "a + b", "a=randint(3,12);b=randint(1,a-1)"),
    ("@/(@-(@pw(@ch(a), @ch(3)), @pw(@ch(b), @ch(3))), @-(@ch(a), @ch(b)))", "a^2 + ab + b^2", "a=randint(4,12);b=randint(2,a-1)"),
    ("@/(@-( @pw(@ch(a), @ch(3)), @ch(k)), @-(@ch(a), @ch(b)))", "a^2 + ab + b^2", "b=randint(1,5);a=b+randint(1,5);k=b*b*b"),
    ("@/(@*(@ch(a), @ch(b)), @ch(a))", "b", "a=randint(2,12);b=randint(2,12)"),
    ("@/(@*(@ch(a), @pw(@ch(b), @ch(2))), @ch(b))", "a*b", "a=randint(1,9);b=randint(2,9)"),
    ("@/(@*(@pw(@ch(a), @ch(2)), @ch(b)), @ch(a))", "a*b", "a=randint(3,12);b=randint(1,9)"),
    ("@/(@-(@*(@ch(a), @ch(c)), @*(@ch(b), @ch(c))), @ch(c))", "a - b", "a=randint(1,15);b=randint(1,15);c=randint(2,9)"),
    ("@/(@*(@pw(@ch(a), @ch(3)), @ch(b)), @pw(@ch(a), @ch(2)))", "a*b", "a=randint(2,9);b=randint(1,9)"),
    ("@pw(@ch(a), @ch(1))", "a", "a=randint(1,20)"),
    ("@/(@pw(@ch(a), @ch(3)), @pw(@ch(a), @ch(2)))", "a", "a=randint(1,15)"),
    ("@*(@pw(@ch(a), @ch(2)), @pw(@ch(a), @ch(3)))", "a^5", "a=randint(1,8)"),
    ("@/(@pw(@ch(a), @ch(n)), @pw(@ch(a), @ch(m)))", "a^(n-m)", "a=randint(2,9);m=randint(1,3);n=m+randint(1,3)"),
    ("@/(@pw(@ch(a), @ch(5)), @pw(@ch(a), @ch(4)))", "a", "a=randint(2,9)"),
    ("@/(@*(@exp(@ch(a)), @exp(@ch(b))), @exp(@+(@ch(a), @ch(b))))", "1", "a=randint(1,5);b=randint(1,5)"),
    ("@*(@exp(@+(@ch(a), @ch(b))), @exp(@-(@ch(c), @+(@ch(a), @ch(b)))))", "exp(c)", "a=1;b=2;c=randint(1,10)"),
    ("@/(@exp(@*(@ch(a), @ch(2))), @exp(@ch(a)))", "exp(a)", "a=randint(1,9)"),
    ("@+( @exp(@ch(a)), @exp(@ch(a)) )", "2*exp(a)", "a=randint(1,9)"),
    ("@/(@exp(@ch(k)), @exp(@ch(k)))", "1", "k=randint(1,20)"),
    ("@+(@*(@ch(a), @ch(x)), @*(@ch(b), @ch(x)))", "(a+b)*x", "a=randint(1,9);b=randint(1,9)"),
    ("@-(@pw(@ch(a), @ch(2)), @*(@ch(2), @ch(a)))", "a^2 - 2a", "a=randint(2,12)"),
    ("@+(@*(@ch(a), @pw(@ch(x), @ch(2))), @*(@ch(b), @pw(@ch(x), @ch(2))))", "(a+b)*x^2", "a=randint(1,9);b=randint(1,9)"),
    ("@-(@*(@ch(3), @pw(@ch(a), @ch(2))), @*(@ch(2), @pw(@ch(a), @ch(2))))", "a^2", "a=randint(2,12)"),
    ("@+(@*(@ch(a), @ch(x)), @ch(a))", "a*(x+1)", "a=randint(1,15)"),
    ("@/(@ch(a), @ch(b))", "a/b", "a=randint(5,20);b=randint(1,a-1)"),
    ("@/(@*(@ch(a), @ch(c)), @*(@ch(b), @ch(c)))", "a/b", "a=randint(1,12);b=randint(1,12);c=randint(2,9)"),
    ("@/(@-(@ch(a), @ch(b)), @-(@ch(c), @ch(b)))", "(a-b)/(c-b)", "a=randint(3,15);b=randint(1,a-1);c=a+randint(1,5)"),
    ("@/(@+(@ch(a), @ch(a)), @ch(a))", "2", "a=randint(2,12)"),
    ("@/(@*(@ch(a), @ch(a)), @ch(a))", "a", "a=randint(2,12)"),
    ("@+(@*(@ch(a), @ch(b)), @*(@ch(a), @ch(c)))", "a*(b+c)", "a=randint(1,12);b=randint(1,12);c=randint(1,12)"),
    ("@-(@*(@ch(k), @ch(x)), @*(@ch(k), @ch(y)))", "k*(x-y)", "k=randint(1,15)"),
    ("@+(@*(@ch(a), @pw(@ch(x), @ch(2))), @*(@ch(a), @pw(@ch(x), @ch(3))))", "a*x^2*(1+x)", "a=randint(1,9)"),
    ("@-(@*(@ch(a), @ch(b)), @*(@ch(a), @ch(d)))", "a*(b-d)", "a=randint(1,12);b=randint(1,12);d=randint(1,12)"),
    ("@*(@ch(k), @+(@ch(a), @ch(b)))", "k*(a+b)", "k=randint(1,20);a=randint(1,20);b=randint(1,20)"),
    ("@-(@+(@ch(a), @ch(b)), @ch(b))", "a", "a=randint(1,20);b=randint(1,20)"),
    ("@+(@-(@ch(a), @ch(b)), @ch(b))", "a", "a=randint(1,20);b=randint(1,20)"),
    ("@*(@/( @ch(a), @ch(b) ), @ch(b))", "a", "a=randint(1,20);b=randint(1,20)"),
    ("@/(@*(@ch(a), @ch(b)), @ch(b))", "a", "a=randint(1,20);b=randint(1,20)"),
    ("@/(@ch(a), @/(@ch(a), @ch(b)))", "b", "a=randint(2,15);b=randint(1,10)")
]


for formula, result, params in formulas:
    db.add(Formula(formula=formula, result=result, params=params))

db.commit()
db.close()

print("✅ Formulas successfully added.")
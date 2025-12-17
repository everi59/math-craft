from fastapi import FastAPI
from test_generate import generate_expression

app = FastAPI()


@app.get('/api/ping')
def send():
    return {"data": generate_expression()}


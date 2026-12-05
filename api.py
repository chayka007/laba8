from fastapi import FastAPI

app = FastAPI()


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.get("/add")
def add_numbers(a: float, b: float):
    return {"result": a + b}

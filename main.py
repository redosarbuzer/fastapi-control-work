from fastapi import FastAPI

app = FastAPI(title="FastAPI Control Work")


@app.get("/")
def greet() -> dict[str, str]:
    return {"message": "Hello, FastAPI!"}


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}

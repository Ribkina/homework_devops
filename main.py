from fastapi import FastAPI

app = FastAPI(
    title="DevOps Homework API",
    description="Учебный сервис с главной и health-проверкой.",
    version="1.0.0",
)


@app.get("/")
def home() -> dict[str, str]:
    return {"message": "DevOps homework service is running"}


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}

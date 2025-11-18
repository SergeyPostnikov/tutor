from fastapi import FastAPI
from api.students.routes import router as students_router
from api.scores.routes import router as scores_router

app = FastAPI(
    title="ЕГЭ-бот API",
    description="API-сервис для регистрации учеников и хранения их баллов ЕГЭ",
    version="0.1.0",
)

app.include_router(students_router)
app.include_router(scores_router)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)

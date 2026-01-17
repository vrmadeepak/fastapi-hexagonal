from fastapi import FastAPI
from src.adapters.http.routes import router as user_router


def create_app() -> FastAPI:
    app = FastAPI(title="User Service")

    @app.get("/health")
    def health():
        return {"status": "ok"}

    app.include_router(user_router)  # 👈 THIS LINE MUST EXIST
    return app


app = create_app()
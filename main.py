
from dotenv import load_dotenv

load_dotenv()

from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from slowapi.errors import RateLimitExceeded
from slowapi import _rate_limit_exceeded_handler

from database import Base, engine
from dependencies import get_current_user, require_role
from limiter import limiter
from models import User, UserRole

from routes.auth import router as auth_router
from routes.admin import router as admin_router
from routes.tasks import router as tasks_router


# Создание таблиц базы данных
Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="Protected JWT API",
    description="Защищённый API с JWT-авторизацией"
)


# Подключение SlowAPI
app.state.limiter = limiter
app.add_exception_handler(
    RateLimitExceeded,
    _rate_limit_exceeded_handler
)


# Настройка CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://newlxp.ru",
        "http://localhost:5173",
        "http://localhost:3000"
    ],
    allow_credentials=True,
    allow_methods=[
        "GET",
        "POST",
        "PATCH",
        "DELETE",
        "OPTIONS"
    ],
    allow_headers=[
        "Authorization",
        "Content-Type"
    ]
)


# Подключение маршрутов
app.include_router(auth_router)
app.include_router(admin_router)
app.include_router(tasks_router)


@app.get("/profile", tags=["users"])
def profile(
    current_user: User = Depends(get_current_user)
):
    return {
        "id": current_user.id,
        "email": current_user.email,
        "role": current_user.role
    }


@app.get("/moderate", tags=["users"])
def moderate_page(
    current_user: User = Depends(
        require_role(
            UserRole.ADMIN,
            UserRole.MODERATOR
        )
    )
):
    return {
        "message": "Страница модератора",
        "user_email": current_user.email
    }


@app.get("/admin-only", tags=["admin"])
def admin_only(
    current_user: User = Depends(
        require_role(UserRole.ADMIN)
    )
):
    return {
        "message": "Доступ разрешён",
        "user_email": current_user.email
    }

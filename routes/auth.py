
from fastapi import APIRouter, Depends, HTTPException, Request, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from celery_app import send_welcome_email
from database import get_session
from limiter import limiter
from models import User
from schemas import UserRegister
from security import hash_password, verify_password, create_token


router = APIRouter(
    prefix="/auth",
    tags=["authentication"]
)


@router.post("/register", status_code=status.HTTP_201_CREATED)
def register(
    data: UserRegister,
    session: Session = Depends(get_session)
):
    email = str(data.email).lower()

    existing = session.execute(
        select(User).where(User.email == email)
    ).scalar_one_or_none()

    if existing:
        raise HTTPException(
            status_code=409,
            detail="Email уже занят"
        )

    user = User(
        email=email,
        hashed_password=hash_password(data.password),
        role="user"
    )

    session.add(user)

    try:
        session.commit()
        session.refresh(user)

    except IntegrityError:
        session.rollback()

        raise HTTPException(
            status_code=409,
            detail="Email уже занят"
        )

    try:
        send_welcome_email.delay(user.email)
    except Exception:
        pass

    return {
        "id": user.id,
        "email": user.email,
        "role": user.role
    }


@router.post("/login")
@limiter.limit("5/minute")
def login(
    request: Request,
    form_data: OAuth2PasswordRequestForm = Depends(),
    session: Session = Depends(get_session)
):
    email = form_data.username.lower()

    user = session.execute(
        select(User).where(User.email == email)
    ).scalar_one_or_none()

    if user is None or not verify_password(
        form_data.password,
        user.hashed_password
    ):
        raise HTTPException(
            status_code=401,
            detail="Неверный email или пароль",
            headers={"WWW-Authenticate": "Bearer"}
        )

    return {
        "access_token": create_token(user.id),
        "token_type": "bearer"
    }

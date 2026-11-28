from fastapi import APIRouter, Depends, HTTPException, status

from fastapi.security import OAuth2PasswordRequestForm

from sqlalchemy.orm import Session
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from app.database import get_db
from app.models.user import User

from app.schemas.user import UserCreate, UserResponse

from app.dependencies.security import hash_password, verify_password

from app.dependencies.jwt import create_access_token


router = APIRouter(prefix="/auth", tags=["Authentication"])


# USER REGISTRATION
@router.post(
    "/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED
)
def register_user(user_data: UserCreate, db: Session = Depends(get_db)):

    existing_user = db.scalar(
        select(User).where(
            (User.username == user_data.username) | (User.email == str(user_data.email))
        )
    )

    if existing_user:
        raise HTTPException(
            status_code=409, detail="Username or email already registered"
        )

    new_user = User(
        username=user_data.username,
        email=str(user_data.email),
        hashed_password=hash_password(user_data.password),
        role="user",
    )

    try:
        db.add(new_user)
        db.commit()
        db.refresh(new_user)

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=409, detail="Username or email already registered"
        )

    return new_user


# USER LOGIN
@router.post("/login")
def login_user(
    form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)
):

    user = db.scalar(select(User).where(User.username == form_data.username))

    if user is None or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    access_token = create_access_token(user_id=user.id)

    return {"access_token": access_token, "token_type": "bearer"}

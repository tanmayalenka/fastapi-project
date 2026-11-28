
from app.database import SessionLocal
from app.models.user import User
from pwdlib import PasswordHash

password_hash = PasswordHash.recommended()

db = SessionLocal()

try:
    user = db.query(User).filter(
        User.id == 1
    ).first()

    if user is None:
        user = User(
            id=1,
            username="devuser",
            email="dev@example.com",
            hashed_password=password_hash.hash(
                "DevelopmentPassword123!"
            ),
            role="user"
        )

        db.add(user)
        db.commit()

        print("Development user created!")

    else:
        print("Development user already exists!")

finally:
    db.close()

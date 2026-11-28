import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.database import Base, get_db
from app.dependencies.jwt import create_access_token
from app.dependencies.security import hash_password
from app.main import app
from app.models.user import User

TEST_DATABASE_URL = "sqlite://"

test_engine = create_engine(
    TEST_DATABASE_URL, connect_args={"check_same_thread": False}, poolclass=StaticPool
)

TestingSessionLocal = sessionmaker(
    bind=test_engine, autoflush=False, expire_on_commit=False
)


@pytest.fixture
def db_session():

    Base.metadata.create_all(bind=test_engine)

    db = TestingSessionLocal()

    test_user = User(
        id=1,
        username="testuser",
        email="test@example.com",
        hashed_password=hash_password("TestPassword123!"),
        role="user",
    )

    db.add(test_user)
    db.commit()

    yield db

    db.close()

    Base.metadata.drop_all(bind=test_engine)


@pytest.fixture
def client(db_session):

    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()


@pytest.fixture
def auth_client(client):

    token = create_access_token(user_id=1)

    client.headers.update({"Authorization": f"Bearer {token}"})

    return client

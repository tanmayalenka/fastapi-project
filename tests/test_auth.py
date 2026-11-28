def test_user_registration(client):

    response = client.post(
        "/auth/register",
        json={
            "username": "john",
            "email": "john@example.com",
            "password": "JohnPassword123!",
        },
    )

    assert response.status_code == 201

    data = response.json()

    assert data["username"] == "john"
    assert data["email"] == "john@example.com"

    # Password must never appear in response
    assert "password" not in data
    assert "hashed_password" not in data


def test_duplicate_registration(client):

    payload = {
        "username": "john",
        "email": "john@example.com",
        "password": "JohnPassword123!",
    }

    client.post("/auth/register", json=payload)

    response = client.post("/auth/register", json=payload)

    assert response.status_code == 409


def test_successful_login(client):

    response = client.post(
        "/auth/login", data={"username": "testuser", "password": "TestPassword123!"}
    )

    assert response.status_code == 200

    data = response.json()

    assert "access_token" in data
    assert data["token_type"] == "bearer"


def test_invalid_login(client):

    response = client.post(
        "/auth/login", data={"username": "testuser", "password": "WrongPassword123!"}
    )

    assert response.status_code == 401


def test_profile_without_token(client):

    response = client.get("/users/me")

    assert response.status_code == 401


def test_profile_with_valid_token(auth_client):

    response = auth_client.get("/users/me")

    assert response.status_code == 200

    assert response.json()["username"] == "testuser"

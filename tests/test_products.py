
def test_create_product(auth_client):

    response = auth_client.post(
        "/products/",
        json={
            "name": "Laptop",
            "description": "Test laptop",
            "price": 75000,
            "quantity": 10,
        },
    )

    assert response.status_code == 201

    data = response.json()

    assert data["name"] == "Laptop"
    assert data["price"] == 75000
    assert data["quantity"] == 10


def test_products_without_token(client):

    response = client.get("/products/")

    assert response.status_code == 401


def test_get_all_products(client):

    client.post(
        "/products/",
        json={
            "name": "Laptop",
            "description": "Test laptop",
            "price": 75000,
            "quantity": 10
        }
    )

    response = client.get("/products/")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_product_by_id(client):

    create_response = client.post(
        "/products/",
        json={
            "name": "Keyboard",
            "description": "Mechanical keyboard",
            "price": 2000,
            "quantity": 5
        }
    )

    product_id = create_response.json()["id"]

    response = client.get(
        f"/products/{product_id}"
    )

    assert response.status_code == 200
    assert response.json()["name"] == "Keyboard"


def test_update_product(client):

    create_response = client.post(
        "/products/",
        json={
            "name": "Mouse",
            "description": "Wireless mouse",
            "price": 1000,
            "quantity": 5
        }
    )

    product_id = create_response.json()["id"]

    response = client.put(
        f"/products/{product_id}",
        json={
            "name": "Gaming Mouse",
            "description": "RGB gaming mouse",
            "price": 2500,
            "quantity": 10
        }
    )

    assert response.status_code == 200
    assert response.json()["name"] == "Gaming Mouse"


def test_partial_update_product(client):

    create_response = client.post(
        "/products/",
        json={
            "name": "Monitor",
            "description": "LED monitor",
            "price": 10000,
            "quantity": 5
        }
    )

    product_id = create_response.json()["id"]

    response = client.patch(
        f"/products/{product_id}",
        json={
            "price": 12000
        }
    )

    assert response.status_code == 200
    assert response.json()["price"] == 12000
    assert response.json()["name"] == "Monitor"


def test_delete_product(client):

    create_response = client.post(
        "/products/",
        json={
            "name": "Speaker",
            "description": "Bluetooth speaker",
            "price": 3000,
            "quantity": 5
        }
    )

    product_id = create_response.json()["id"]

    response = client.delete(
        f"/products/{product_id}"
    )

    assert response.status_code == 204

    get_response = client.get(
        f"/products/{product_id}"
    )

    assert get_response.status_code == 404


def test_create_product_invalid_price(client):

    response = client.post(
        "/products/",
        json={
            "name": "Laptop",
            "description": "Test",
            "price": -100,
            "quantity": 5
        }
    )

    assert response.status_code == 422


def test_create_product_invalid_name(client):

    response = client.post(
        "/products/",
        json={
            "name": "PC",
            "description": "Test",
            "price": 1000,
            "quantity": 5
        }
    )

    assert response.status_code == 422


def test_product_not_found(client):

    response = client.get("/products/9999")

    assert response.status_code == 404


def test_update_product_empty_payload(client):

    response = client.patch(
        "/products/9999",
        json={}
    )

    assert response.status_code == 422


from app.dependencies.jwt import create_access_token
from app.models.user import User


def test_user_cannot_access_another_users_product(auth_client, db_session):

    # User 1 creates a product
    response = auth_client.post(
        "/products/",
        json={
            "name": "Laptop",
            "description": "John's laptop",
            "price": 75000,
            "quantity": 5,
        },
    )

    product_id = response.json()["id"]

    # Create a second user
    second_user = User(
        username="mary",
        email="mary@example.com",
        hashed_password="unused-test-hash",
        role="user",
    )

    db_session.add(second_user)
    db_session.commit()
    db_session.refresh(second_user)

    # Generate token for second user
    mary_token = create_access_token(user_id=second_user.id)

    # Mary attempts to access John's product
    response = auth_client.get(
        f"/products/{product_id}", headers={"Authorization": f"Bearer {mary_token}"}
    )

    assert response.status_code == 404

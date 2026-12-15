def test_register_user(client):
    response=client.post(
        "/users/register",
        json={
            "username":"sunil",
            "email":"sunil@gmail.com",
            "password":"sunil123"
        }
    )

    assert response.status_code==201

    data=response.json()

    assert data["username"]=="sunil"
    assert data["email"]=="sunil@gmail.com"
    assert "hashed_password" not in data
    assert "password" not in data

def test_duplicate_username(client):
    payload = {
        "username": "sunil",
        "email": "sunil@gmail.com",
        "password": "sunil12345"
    }

    client.post("/users/register", json=payload)

    response = client.post(
        "/users/register",
        json={
            "username": "sunil",
            "email": "arun@gmail.com",
            "password": "arun12345"
        }
    )

    assert response.status_code == 409

def test_duplicate_email(client):
    payload = {
        "username": "Arun",
        "email": "sunil@gmail.com",
        "password": "sunil12345"
    }

    client.post("/users/register", json=payload)

    response = client.post(
        "/users/register",
        json={
            "username": "sunil",
            "email": "sunil@gmail.com",
            "password": "arun12345"
        }
    )

    assert response.status_code == 409

def test_short_password(client):
    response = client.post(
            "/users/register",
            json={
                "username": "sunil",
                "email": "sunil@gmail.com",
                "password": "sunil"
            }
        )
    
    assert response.status_code == 422
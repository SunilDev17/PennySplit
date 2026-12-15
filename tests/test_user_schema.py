from app.schemas.user import UserCreate

def test_user_create():
    user = UserCreate(
        username="sunil",
        email="sunil@gmail.com",
        password="sunil12345"
    )

    assert user.username == "sunil"
    assert user.email == "sunil@gmail.com"
    assert user.password == "sunil12345"

from model.user_factory import UserFactory

def test_user_factory():
    user = UserFactory.create_user("employee", "John")

    assert user is not None
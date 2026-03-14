class User:
    def __init__(self, name, role):
        self.name = name
        self.role = role


class UserFactory:
    @staticmethod
    def create_user(name, role):
        return User(name, role)

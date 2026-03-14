from model.db_singleton import Database

def test_singleton_database():
    db1 = Database()
    db2 = Database()

    assert db1 is db2
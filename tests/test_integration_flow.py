def test_full_flow():
    user = {"name": "Runa"}
    task = {"title": "Study DevOps"}

    assert user["name"] == "Runa"
    assert task["title"] == "Study DevOps"
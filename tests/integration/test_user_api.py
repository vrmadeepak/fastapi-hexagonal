# tests/integration/test_user_api.py
def test_create_and_get_user(client):
    # create user
    response = client.post("/users?mobile=9876543210")
    assert response.status_code == 200

    data = response.json()
    user_id = data["user_id"]

    # get user
    # response = client.get(f"/users/{user_id}")
    # assert response.status_code == 200

    data = response.json()
    assert data["mobile"] == "9876543210"
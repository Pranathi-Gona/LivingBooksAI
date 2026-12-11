import pytest


def test_register_and_login(client):
    email = "tester@livingbooks.ai"
    password = "securePassword123!"

    # 1. Register
    reg_res = client.post("/api/auth/register", json={
        "full_name": "Test Student",
        "email": email,
        "password": password,
        "confirm_password": password
    })
    # If user already exists in db, accept 400 or 201
    assert reg_res.status_code in [201, 400]

    # 2. Duplicate registration rejection
    dup_res = client.post("/api/auth/register", json={
        "full_name": "Test Student",
        "email": email,
        "password": password,
        "confirm_password": password
    })
    assert dup_res.status_code == 400

    # 3. Successful login
    login_res = client.post("/api/auth/login", json={
        "email": email,
        "password": password
    })
    assert login_res.status_code == 200
    token_data = login_res.json()
    assert "access_token" in token_data
    token = token_data["access_token"]

    # 4. Check protected /me endpoint
    me_res = client.get("/api/auth/me", headers={"Authorization": f"Bearer {token}"})
    assert me_res.status_code == 200
    assert me_res.json()["email"] == email

    # 5. Invalid password rejected
    bad_login = client.post("/api/auth/login", json={
        "email": email,
        "password": "wrongpassword"
    })
    assert bad_login.status_code == 401

import pytest
from httpx import AsyncClient

#esto permite tests asíncronos
pytestmark = pytest.mark.asyncio

async def test_register_user(client: AsyncClient):
    payload = {
        "name": "Test User",
        "email": "test@example.com",
        "password": "strongpassword123"
    }
    response = await client.post("/api/v1/auth/register", json=payload)
    
    assert response.status_code == 201
    data = response.json()
    assert data["email"] == payload["email"]
    assert "id" in data
    assert "password" not in data 

async def test_login_user(client: AsyncClient):
    register_payload = {
        "name": "Login User",
        "email": "login@example.com",
        "password": "mypassword"
    }
    await client.post("/api/v1/auth/register", json=register_payload)

    login_payload = {
        "email": "login@example.com",
        "password": "mypassword"
    }
    response = await client.post("/api/v1/auth/login", json=login_payload)
    
    assert response.status_code == 200
    assert response.cookies.get("access_token") is not None
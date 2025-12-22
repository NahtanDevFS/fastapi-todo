import pytest
from httpx import AsyncClient

pytestmark = pytest.mark.asyncio

async def authenticate_client(client: AsyncClient, email="todo@test.com", password="pass"):
    await client.post("/api/v1/auth/register", json={"name": "Todo User", "email": email, "password": password})
    login_res = await client.post("/api/v1/auth/login", json={"email": email, "password": password})
    
    client.cookies.update(login_res.cookies)

async def test_create_todo_authenticated(client: AsyncClient):
    await authenticate_client(client)
    
    payload = {
        "title": "Aprender Pytest",
        "description": "Escribir tests unitarios",
        "priority": 3
    }
    response = await client.post("/api/v1/todos/", json=payload)
    
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == payload["title"]
    assert data["user_id"] is not None

async def test_create_todo_unauthenticated(client: AsyncClient):
    payload = {
        "title": "Hack",
        "description": "Intento sin login",
        "priority": 1
    }
    response = await client.post("/api/v1/todos/", json=payload)
    
    assert response.status_code == 401
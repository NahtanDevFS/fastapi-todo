from fastapi import FastAPI
from contextlib import asynccontextmanager
from core.database import engine, Base
from api.v1.endpoints import users_todo, users

#Función para crear las tablas al inicio (solo para desarrollo/pruebas)
@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield

app = FastAPI(title="todo-app API", lifespan=lifespan)

#app = FastAPI()

# Incluir router
app.include_router(users_todo.router, prefix="/api/v1/users_todo", tags=["items_todo"])
app.include_router(users.router, prefix="/api/v1/users", tags=["users"])

@app.get("/")
def read_root():
    return {"message": "API funcionando"}
from fastapi import FastAPI
from contextlib import asynccontextmanager
from core.database import engine, Base
from api.v1 import auth, todos
from fastapi.middleware.cors import CORSMiddleware


#Función para crear las tablas al inicio (solo para desarrollo/pruebas)
@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield

app = FastAPI(title="todo-app API", lifespan=lifespan)

origins = [
    "http://localhost:3000",      
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,         
    allow_credentials=True,         
    allow_methods=["*"],           
    allow_headers=["*"],           
)
# Incluir router
app.include_router(todos.router, prefix="/api/v1/todos", tags=["items_todo"])
app.include_router(auth.router, prefix="/api/v1/auth", tags=["users"])

@app.get("/")
def read_root():
    return {"message": "API funcionando"}
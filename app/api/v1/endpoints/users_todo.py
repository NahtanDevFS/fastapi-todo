from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List

from core.database import get_db
from schemas.user_todo_list import UserCreate, UserResponse, TodoCreate, TodoResponse
from crud import todo_app_crud

router = APIRouter()

#crear un usuario
@router.post("/users/", response_model=UserResponse)
async def create_user(user: UserCreate, db: AsyncSession = Depends(get_db)):
    db_user = await todo_app_crud.create_user(db, user)
    return db_user



#crear una tarea de un usuario
@router.post("/users/{user_id}/todos/", response_model=TodoResponse)
async def create_todo(user_id: int, todo: TodoCreate, db: AsyncSession = Depends(get_db)):
    db_user = await todo_app_crud.get_user_by_id(db, user_id)
    if db_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return await todo_app_crud.create_todo(db, todo, user_id)


#obtner todos los usuario y sus tareas creadas
@router.get("/users/{user_id}", response_model=List[UserResponse])
async def read_user(
    skip: int = 0, 
    limit: int = 100, 
    db: AsyncSession = Depends(get_db)):
    db_user = await todo_app_crud.get_todos_by_user(db, skip, limit)
    return db_user
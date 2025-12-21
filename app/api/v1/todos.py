from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from core.database import get_db
from models.user_todo_list import Todo
from schemas.user_todo_list import TodoCreate, TodoResponse, TodoUpdate
from api.deps import CurrentUser

router = APIRouter()

@router.get("/", response_model=List[TodoResponse])
async def read_my_todos(
    current_user: CurrentUser, #esto valida la cookie y me da el usuario
    db: AsyncSession = Depends(get_db)
):
    query = select(Todo).where(Todo.user_id == current_user.id)
    result = await db.execute(query)
    return result.scalars().all()

@router.post("/", response_model=TodoResponse)
async def create_todo(
    todo_in: TodoCreate,
    current_user: CurrentUser, #ya sabemos quién es
    db: AsyncSession = Depends(get_db)
):
    new_todo = Todo(
        **todo_in.model_dump(),
        user_id=current_user.id
    )
    db.add(new_todo)
    await db.commit()
    await db.refresh(new_todo)
    return new_todo

#actualizar tareas
@router.patch("/{todo_id}", response_model=TodoResponse)
async def update_todo(
    todo_id: int,
    todo_update: TodoUpdate,
    current_user: CurrentUser,
    db: AsyncSession = Depends(get_db)
):
    query = select(Todo).where(Todo.id == todo_id, Todo.user_id == current_user.id)
    result = await db.execute(query)
    todo_db = result.scalars().first()

    if not todo_db:
        raise HTTPException(status_code=404, detail="Tarea no encontrada o no tienes permiso")

    #actualizar solo los campos que envió el usuario, exclude_unset=True ignora los campos que no venían en el JSON
    update_data = todo_update.model_dump(exclude_unset=True) 

    for key, value in update_data.items():
        setattr(todo_db, key, value) #esto actualiza el atributo del objeto

    db.add(todo_db)
    await db.commit()
    await db.refresh(todo_db)
    
    return todo_db



@router.delete("/{todo_id}")
async def delete_todo(
    todo_id: int,
    current_user: CurrentUser,
    db: AsyncSession = Depends(get_db)
):
    #buscar la task
    query = select(Todo).where(Todo.id == todo_id, Todo.user_id == current_user.id)
    result = await db.execute(query)
    todo_db = result.scalars().first()

    if not todo_db:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")

    await db.delete(todo_db)
    await db.commit()

    return {"message": "Tarea eliminada correctamente"}
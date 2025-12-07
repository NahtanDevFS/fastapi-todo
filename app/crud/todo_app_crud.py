from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from models.user_todo_list import User, Todo
from schemas.user_todo_list import UserCreate, TodoCreate

async def create_user(db: AsyncSession, user: UserCreate):
    db_user = User(**user.model_dump())
    db.add(db_user)
    await db.commit()
    await db.refresh(db_user, attribute_names=["todo_user"])
    return db_user

async def get_user_by_id(db: AsyncSession, user_id: int):
    stmt = select(User).where(User.id == user_id).options(selectinload(User.todo_user))
    result = await db.execute(stmt)
    return result.scalars().first()

async def create_todo(db: AsyncSession, todo: TodoCreate, user_id: int):
    new_todo = Todo(**todo.model_dump(), user_id=user_id)
    db.add(new_todo)
    await db.commit()
    await db.refresh(new_todo)
    return new_todo

async def get_todos_by_user(db: AsyncSession, skip: int = 0, limit: int = 100):
    # selectinload le dice a la DB "traeme los usuarios Y también sus tareas"
    # en una consulta optimizada, sin esto, la lista de tareas vendría vacía o daría error.
    query = select(User).options(selectinload(User.todo_user)).offset(skip).limit(limit)
    result = await db.execute(query)
    return result.scalars().all()
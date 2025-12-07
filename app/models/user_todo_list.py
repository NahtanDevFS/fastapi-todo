from sqlalchemy import ForeignKey, String, Boolean, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import List
from core.database import Base

class User(Base):
    __tablename__ = "user"
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String, index=True)
    email: Mapped[str] = mapped_column(String, unique=True, index=True)
    password: Mapped[str] = mapped_column(String)

    #cascade="all, delete-orphan" significa que si borro el proyecto, borra sus tareas
    todo_user: Mapped[List["Todo"]] = relationship(back_populates="user", cascade="all, delete-orphan")

class Todo(Base):
    __tablename__ = "todo_user"
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    title: Mapped[str] = mapped_column(String, index=True)
    description: Mapped[str] = mapped_column(String, index=True)
    priority: Mapped[int] = mapped_column(Integer, index=True) #1: baja, 2: intermedia, 3: alta
    state: Mapped[int] = mapped_column(Integer, index=True) #1: pendiente, 2: completada, 3: atrasada
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey("user.id"))

    #esto dice que una tarea de todo_user puede tener un solo usuario
    user: Mapped["User"] = relationship(back_populates="todo_user")
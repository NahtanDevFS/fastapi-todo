from sqlalchemy import ForeignKey, String, Boolean, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import List
from core.database import Base

class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String, index=True)
    email: Mapped[str] = mapped_column(String, unique=True, index=True)
    password: Mapped[str] = mapped_column(String)

    #cascade="all, delete-orphan" significa que si borro el proyecto, borra sus tareas
    todos: Mapped[List["Todo"]] = relationship(back_populates="owner", cascade="all, delete-orphan")

class Todo(Base):
    __tablename__ = "todos"
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    title: Mapped[str] = mapped_column(String, index=True)
    description: Mapped[str] = mapped_column(String, index=True)
    priority: Mapped[int] = mapped_column(Integer, index=True) #1: baja, 2: intermedia, 3: alta
    state: Mapped[int] = mapped_column(Integer, index=True) #1: pendiente, 2: completada, 3: atrasada
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey("users.id"))

    #esto dice que una tarea de todo_user puede tener un solo usuario
    owner: Mapped["User"] = relationship(back_populates="todos")
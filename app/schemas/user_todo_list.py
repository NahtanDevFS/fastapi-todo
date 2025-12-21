from pydantic import BaseModel, ConfigDict, EmailStr
from typing import List, Optional

#schemas para las todo task
class TodoBase(BaseModel):
    title: str
    description: str
    priority: int
    state: int = 1 #inicialmente será 1, es decir, pendiente

class TodoCreate(TodoBase):
    pass

class TodoUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    priority: Optional[int] = None
    state: Optional[int] = None

class TodoResponse(TodoBase):
    id: int
    user_id: int
    # Devolvemos el ID del padre para referencia
    
    # Esto es obligatorio para que pydantic lea los objetos de SQLAlchemy
    model_config = ConfigDict(from_attributes=True)

#schemas para los usuarios
class UserBase(BaseModel):
    name: str
    email: str

class UserCreate(UserBase):
    password: str

class UserResponse(UserBase):
    id: int
    
    model_config = ConfigDict(from_attributes=True)


class UserLogin(BaseModel):
    email: EmailStr
    password: str

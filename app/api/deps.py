from typing import Annotated
from fastapi import Depends, HTTPException, status, Request
from jose import jwt, JWTError
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from core.database import get_db
from core.security import SECRET_KEY, ALGORITHM
from models.user_todo_list import User

async def get_current_user(
    request: Request, 
    db: AsyncSession = Depends(get_db)
) -> User:
    token = request.cookies.get("access_token")
    if not token:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    token = token.replace("Bearer ", "") if token.startswith("Bearer ") else token

    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        email: str = payload.get("sub")
        if email is None:
            raise HTTPException(status_code=401, detail="Token invalid")
    except JWTError:
        raise HTTPException(status_code=401, detail="Token invalid")

    query = select(User).where(User.email == email)
    user = await db.scalar(query)
    
    if user is None:
        raise HTTPException(status_code=401, detail="User not found")
        
    return user

CurrentUser = Annotated[User, Depends(get_current_user)]
from fastapi import APIRouter, Depends, HTTPException, Response, status
from core.security import verify_password, create_access_token
from sqlalchemy.orm import Session
from sqlalchemy.future import select
from core.security import get_password_hash 
from schemas.user_todo_list import UserCreate, UserResponse, UserLogin
from models.user_todo_list import User
from sqlalchemy.ext.asyncio import AsyncSession
from core.database import get_db

router = APIRouter()

@router.post("/register", response_model=UserResponse)
async def register_user(user_in: UserCreate, db: AsyncSession = Depends(get_db)):

    hashed_pwd = get_password_hash(user_in.password)

    new_user = User(
        name=user_in.name,
        email=user_in.email,
        password=hashed_pwd,
    )

    db.add(new_user)
    await db.commit()
    await db.refresh(new_user)
    
    return new_user


@router.post("/login")
async def login(user_credentials: UserLogin, response: Response, db: AsyncSession = Depends(get_db)):
    searchResult = await db.execute(select(User).where(User.email == user_credentials.email))
    user = searchResult.scalars().first()

    if not user or not verify_password(user_credentials.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, 
            detail="Credenciales incorrectas"
        )
    
    access_token = create_access_token(data={"sub": user.email, "user_id": user.id})

    response.set_cookie(
        key="access_token",
        value=f"Bearer {access_token}",
        httponly=True,   #crítico, ya que javaScript no puede leer esto por protección XSS
        max_age=30 * 60, # aqui debe ir ACCESS_TOKEN_EXPIRE_MINUTES que es una variable de entorno, pero de momento lo dejaré así
        expires=30* 60, # aquí lo mismo
        samesite="lax",  #Protección CSRF (Lax es bueno para navegación normal)
        secure=False,    #True para HTTPS (Producción), False para Development
        # domain="localhost" #A veces necesario si hay problemas de dominios cruzados
    )

    return {"message": "Inicio de sesión exitoso", "user": user.name}
    

@router.post("/logout")
async def logout(response: Response):
    response.delete_cookie("access_token")
    return {"message": "Sesión cerrada"}
from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy.orm import Session
from core.security import verify_password, create_access_token
from schemas import UserLogin # Pydantic model con email y password

router = APIRouter()
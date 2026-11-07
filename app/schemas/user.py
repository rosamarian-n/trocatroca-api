from datetime import datetime

from pydantic import BaseModel, EmailStr


class UserCreate(BaseModel):
    nome: str
    email: EmailStr
    senha: str
    cidade: str | None = None
    telefone: str | None = None


class UserResponse(BaseModel):
    id: int
    nome: str
    email: str
    cidade: str | None = None
    telefone: str | None = None
    created_at: datetime

    class Config:
        orm_mode = True
        from_attributes = True

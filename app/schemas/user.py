from pydantic import BaseModel


class UserCreate(BaseModel):
    email: str
    name: str
    password: str


class UserResponse(BaseModel):
    id: int
    email: str
    name: str

    class Config:
        from_attributes = True


class LoginRequest(BaseModel):
    email: str
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


class FormulaBase(BaseModel):
    latex: str
    result: str | None = None


class FormulaCreate(FormulaBase):
    pass


class FormulaResponse(FormulaBase):
    id: int

    class Config:
        from_attributes = True

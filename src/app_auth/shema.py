from pydantic import BaseModel, EmailStr


class Register(BaseModel):

    user_name: str
    email: EmailStr
    number: str
    password: str

class Login(BaseModel):

    number: str | None
    email: EmailStr | None
    password: str

class Update(BaseModel):

    user_name: str | None
    number: str | None
    email: EmailStr | None
    password: str | None
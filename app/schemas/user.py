from pydantic import BaseModel, ConfigDict, EmailStr, Field


# User registration
class UserCreate(BaseModel):
    username: str = Field(min_length=3, max_length=50)

    email: EmailStr

    password: str = Field(min_length=8, max_length=128)


# User response
class UserResponse(BaseModel):
    id: int
    username: str
    email: EmailStr
    role: str

    model_config = ConfigDict(from_attributes=True)


# Login request
class UserLogin(BaseModel):
    username: str
    password: str

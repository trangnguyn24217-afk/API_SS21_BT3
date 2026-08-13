from pydantic import BaseModel, ConfigDict, EmailStr, Field, field_validator


class RegisterRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8)
    full_name: str = Field(min_length=1, max_length=255)

    @field_validator("password")
    @classmethod
    def validate_password(cls, value: str) -> str:
        if not any(char.isupper() for char in value):
            raise ValueError("Mật khẩu phải có ít nhất một chữ hoa")
        if not any(char.islower() for char in value):
            raise ValueError("Mật khẩu phải có ít nhất một chữ thường")
        if not any(char.isdigit() for char in value):
            raise ValueError("Mật khẩu phải có ít nhất một chữ số")
        return value

    @field_validator("email", "full_name")
    @classmethod
    def strip_values(cls, value: str) -> str:
        return value.strip()


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    email: EmailStr
    full_name: str
    role: str
    is_active: bool


class RegisterResponse(BaseModel):
    message: str
    data: UserResponse


class TokenResponse(BaseModel):
    access_token: str
    token_type: str
    expires_in: int

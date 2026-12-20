from re import match
from uuid import UUID

from pydantic import BaseModel, EmailStr, Field, field_validator


class UserSchemaRead(BaseModel):
    id: UUID
    username: str
    email: EmailStr
    lvl: int
    xp: int
    is_admin: bool
    current_rank_id: UUID | None
    profile_picture: str | None
    gold: int
    language: str
    timezone: str


class UserSchemaPatchEmail(BaseModel):
    new_email: EmailStr
    password: str = Field(min_length=8, max_length=50)


class UserSchemaPatchPassword(BaseModel):
    old_password: str
    new_password: str = Field(min_length=8, max_length=50)


class UserSignInSchema(BaseModel):
    username_or_email: str
    password: str


class UserSchemaCreateAuth(BaseModel):
    username: str = Field(min_length=4, max_length=15)
    email: EmailStr
    password: str = Field(min_length=8, max_length=50)

    @field_validator("username")
    @classmethod
    def validate_username_chars(cls, username: str) -> str:
        pattern = r"^[a-zA-Z][a-zA-Z0-9!#$%^&*_-]+$"
        if match(pattern, username):
            return username
        raise ValueError(
            "You should use only english chars, numbers, !, #, $, %, ^, &, *, _, -."
        )


class RankSchema(BaseModel):
    id: UUID
    user_id: UUID
    title: str

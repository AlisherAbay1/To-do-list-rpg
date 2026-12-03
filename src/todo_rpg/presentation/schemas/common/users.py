from re import match
from uuid import UUID

from fastapi import HTTPException
from pydantic import BaseModel, EmailStr, field_validator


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


class UserSchemaCreate(BaseModel):
    username: str
    email: EmailStr
    password: str
    lvl: int = 1
    xp: int = 0
    is_admin: bool = False
    current_rank_id: UUID | None = None
    profile_picture: str | None = None
    gold: int = 0
    language: str = "eng"
    timezone: str = "UTC"


class UserSchemaPatchEmail(BaseModel):
    new_email: EmailStr
    password: str

    @field_validator("password")
    @classmethod
    def validate_password_length(cls, password: str) -> str:
        if len(password) > 3 and len(password) < 50:
            return password
        raise HTTPException(
            500, "Password should be at least 8 chars and less than 50."
        )


class UserSchemaPatchPassword(BaseModel):
    old_password: str
    new_password: str

    @field_validator("new_password")
    @classmethod
    def validate_password_length(cls, password: str) -> str:
        if len(password) > 3 and len(password) < 50:
            return password
        raise HTTPException(
            500, "Password should be at least 8 chars and less than 50."
        )


class UserSignInSchema(BaseModel):
    username_or_email: str
    password: str


class UserSuccessAuthSchema(BaseModel):
    username: str
    email: str
    message: str


class UserNewEmailSchema(BaseModel):
    new_email: str
    message: str


class UserSchemaCreateAuth(BaseModel):
    username: str
    email: EmailStr
    password: str

    @field_validator("username")
    @classmethod
    def validate_username_chars(cls, username: str) -> str:
        pattern = r"^[a-zA-Z][a-zA-Z0-9!#$%^&*_-]+$"
        if match(pattern, username):
            return username
        raise HTTPException(
            500,
            "You should use only english chars, numbers, !, @, #, $, %, ^, &, *, _, -.",
        )

    @field_validator("username")
    @classmethod
    def validate_username_length(cls, username: str):
        if len(username) > 3 and len(username) < 16:
            return username
        raise HTTPException(
            500, "Username should be at least 3 chars and less than 16."
        )

    @field_validator("password")
    @classmethod
    def validate_password_length(cls, password: str) -> str:
        if len(password) > 3 and len(password) < 50:
            return password
        raise HTTPException(
            500, "Password should be at least 8 chars and less than 50."
        )


class RankSchema(BaseModel):
    id: UUID
    user_id: UUID
    title: str

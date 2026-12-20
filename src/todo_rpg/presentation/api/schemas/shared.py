from typing import Annotated

from pydantic import BaseModel, Field

# Matches String(255) columns in the database.
ShortText = Annotated[str, Field(min_length=1, max_length=255)]

MAX_XP = 1_000_000
MAX_GOLD = 1_000_000


class MessageSchema(BaseModel):
    message: str


class TimeSchema(BaseModel):
    hours: int
    minutes: int
    seconds: int

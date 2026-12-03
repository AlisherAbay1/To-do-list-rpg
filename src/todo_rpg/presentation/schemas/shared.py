from pydantic import BaseModel


class MessageSchema(BaseModel):
    message: str


class TimeSchema(BaseModel):
    hours: int
    minutes: int
    seconds: int

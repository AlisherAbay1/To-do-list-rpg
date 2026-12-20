from datetime import datetime
from typing import Annotated
from uuid import UUID

from pydantic import BaseModel, Field

from todo_rpg.presentation.api.schemas.shared import MAX_XP, ShortText


class SkillSchemaRead(BaseModel):
    id: UUID
    user_id: UUID
    title: str
    description: str | None
    icon: str | None
    lvl: int
    xp: int
    deleted: bool
    deleted_at: datetime | None


class SkillSchemaCreate(BaseModel):
    title: ShortText
    description: str | None
    icon: str | None = None
    lvl: int = Field(default=1, ge=1)
    xp: int = Field(default=0, ge=0, le=MAX_XP)


class SkillSchemaUpdate(BaseModel):
    title: ShortText | None = None
    description: str | None = None
    icon: str | None = None
    lvl: Annotated[int, Field(ge=1)] | None = None
    xp: Annotated[int, Field(ge=0, le=MAX_XP)] | None = None


class SkillShortSchema(BaseModel):
    id: UUID
    title: str
    description: str | None
    icon: str | None
    lvl: int
    xp: int


class SkillRequirementsSchema(BaseModel):
    skill: SkillShortSchema
    required_lvl: int


class SkillRequirementsWithFitRequirementSchema(BaseModel):
    skill: SkillShortSchema
    required_lvl: int
    fit_requirement: bool

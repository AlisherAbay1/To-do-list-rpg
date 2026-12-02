from datetime import datetime
from uuid import UUID

from pydantic import BaseModel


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
    title: str
    description: str | None
    icon: str | None = None
    lvl: int = 1
    xp: int = 0


class SkillSchemaUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    icon: str | None = None
    lvl: int | None = None
    xp: int | None = None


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

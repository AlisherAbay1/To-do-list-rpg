from pydantic import BaseModel

from todo_rpg.presentation.api.schemas.common import (
    ItemSchemaRead,
    SkillRequirementsSchema,
)


class ItemWithRequirementsSchema(BaseModel):
    item: ItemSchemaRead
    requirements: list[SkillRequirementsSchema]

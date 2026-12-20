from todo_rpg.application.dto import SkillCreateDTO, SkillUpdateDTO
from todo_rpg.domain.sentinel_types import UNSET
from todo_rpg.presentation.api.schemas import SkillSchemaCreate, SkillSchemaUpdate


class SkillSchemaMapper:
    @staticmethod
    def to_create_dto(schema: SkillSchemaCreate) -> SkillCreateDTO:
        dto = SkillCreateDTO(
            title=schema.title,
            description=schema.description,
            icon=schema.icon,
            lvl=schema.lvl,
            xp=schema.xp,
        )
        return dto

    @staticmethod
    def to_update_dto(schema: SkillSchemaUpdate) -> SkillUpdateDTO:
        clean_data = schema.model_dump(exclude_unset=True)
        dto = SkillUpdateDTO(
            title=clean_data.get("title", UNSET),
            description=clean_data.get("description", UNSET),
            icon=clean_data.get("icon", UNSET),
            lvl=clean_data.get("lvl", UNSET),
            xp=clean_data.get("xp", UNSET),
        )
        return dto

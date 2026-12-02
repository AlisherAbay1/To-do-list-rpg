from dataclasses import dataclass

from todo_rpg.application.dto.common import ItemDTO, SkillRequirementsDTO


@dataclass
class ItemWithRequirementsDTO:
    item: ItemDTO
    requirements: list[SkillRequirementsDTO]

from todo_rpg.application.dto import TaskCategoryCreateDTO, TaskCategoryUpdateDTO
from todo_rpg.domain.sentinel_types import UNSET
from todo_rpg.presentation.api.schemas import (
    TaskCategorySchemaCreate,
    TaskCategorySchemaUpdate,
)


class TaskCategoriesSchemaMapper:
    @staticmethod
    def to_create_dto(schema: TaskCategorySchemaCreate) -> TaskCategoryCreateDTO:
        dto = TaskCategoryCreateDTO(title=schema.title, color=schema.color)
        return dto

    @staticmethod
    def to_update_dto(schema: TaskCategorySchemaUpdate) -> TaskCategoryUpdateDTO:
        data = schema.model_dump(exclude_unset=True)
        dto = TaskCategoryUpdateDTO(
            title=data.get("title") or UNSET, color=data.get("color") or UNSET
        )
        return dto

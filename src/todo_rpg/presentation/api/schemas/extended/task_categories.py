from uuid import UUID

from pydantic import BaseModel

from todo_rpg.presentation.api.schemas import TaskSchemaRead


class TaskCategoryWithTasksSchema(BaseModel):
    id: UUID
    user_id: UUID
    title: str
    color: str

    tasks: list[TaskSchemaRead]

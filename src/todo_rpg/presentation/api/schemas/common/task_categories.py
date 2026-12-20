from uuid import UUID

from pydantic import BaseModel

from todo_rpg.presentation.api.schemas.shared import ShortText


class TaskCategoriesSchema(BaseModel):
    id: UUID
    user_id: UUID
    title: str
    color: str


class CreateTaskCategorySchema(BaseModel):
    title: ShortText
    color: ShortText


class UpdateTaskCategorySchema(BaseModel):
    title: ShortText | None = None
    color: ShortText | None = None

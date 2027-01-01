from uuid import UUID

from dishka.integrations.fastapi import DishkaRoute, FromDishka
from fastapi import APIRouter, Query

from todo_rpg.application.interactors.task_categories import (
    CreateCurrentUserTaskCategoryInteractor,
    DeleteCurrentUserTaskCategoryByIdInteractor,
    GetAllTaskCategoriesInteractor,
    GetCurrentUserTaskCategoriesInteractor,
    GetCurrentUserTaskCategoryByIdInteractor,
    UpdateCurrentUserTaskCategoryInteractor,
)
from todo_rpg.presentation.api.mappers import TaskCategoriesSchemaMapper
from todo_rpg.presentation.api.schemas import (
    CreateTaskCategorySchema,
    TaskCategoriesSchema,
    TaskCategoryWithTasksSchema,
    UpdateTaskCategorySchema,
)

router = APIRouter(prefix="/task_categories", route_class=DishkaRoute)


@router.get("", response_model=list[TaskCategoriesSchema])
async def get_all_task_categories(
    interactor: FromDishka[GetAllTaskCategoriesInteractor],
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
):
    return await interactor(limit, offset)


@router.get("/me", response_model=list[TaskCategoriesSchema])
async def get_current_user_task_categories(
    interactor: FromDishka[GetCurrentUserTaskCategoriesInteractor],
):
    return await interactor()


@router.get("/me/{task_category_id}", response_model=TaskCategoryWithTasksSchema)
async def get_current_user_task_category_by_id(
    interactor: FromDishka[GetCurrentUserTaskCategoryByIdInteractor],
    task_category_id: UUID,
    get_tasks: bool,
):
    return await interactor(task_category_id, get_tasks)


@router.post("/me", response_model=TaskCategoriesSchema)
async def create_current_user_task_category(
    schema: CreateTaskCategorySchema,
    interactor: FromDishka[CreateCurrentUserTaskCategoryInteractor],
):
    dto = TaskCategoriesSchemaMapper.to_create_dto(schema)
    return await interactor(dto)


@router.patch("/me/{task_category_id}", response_model=TaskCategoriesSchema)
async def update_current_user_task_category(
    task_category_id: UUID,
    schema: UpdateTaskCategorySchema,
    interactor: FromDishka[UpdateCurrentUserTaskCategoryInteractor],
):
    dto = TaskCategoriesSchemaMapper.to_update_dto(schema)
    return await interactor(task_category_id, dto)


@router.delete("/me/{task_category_id}", status_code=204)
async def delete_current_user_task_category_by_id(
    interactor: FromDishka[DeleteCurrentUserTaskCategoryByIdInteractor],
    task_category_id: UUID,
):
    return await interactor(task_category_id)

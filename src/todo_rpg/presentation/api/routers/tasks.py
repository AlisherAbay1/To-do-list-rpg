from typing import Annotated

from dishka.integrations.fastapi import DishkaRoute, FromDishka
from fastapi import APIRouter, Cookie, Depends, HTTPException, Query
from pydantic import UUID7

from todo_rpg.application.interactors import (
    CompleteTaskInteractor,
    CreateCurrentUserTaskInteractor,
    DeleteCurrentUserTaskInteractor,
    GetAllTasksInteractor,
    GetCurrentUserDailyTasksInteractor,
    GetCurrentUserDeletedTasksInteractor,
    GetCurrentUserTaskInteractor,
    GetCurrentUserTasksInteractor,
    GetOverdueTasksInteractor,
    GetTodaysDeadlineInteractor,
    UncompleteTaskInteractor,
    UpdateCurrentUserTaskInteractor,
)
from todo_rpg.presentation.api.mappers import TaskSchemaMapper
from todo_rpg.presentation.api.schemas import (
    TaskFilterParams,
    TaskSchemaCreate,
    TaskSchemaRead,
    TaskSchemaUpdate,
    TaskShortSchema,
    TaskSortParams,
    TaskWithSkillsAndItemsSchemaRead,
    TaskWithUserAndSkillsSchema,
)

router = APIRouter(prefix="/tasks", route_class=DishkaRoute)


@router.get("", response_model=list[TaskSchemaRead])
async def get_all_tasks(
    interactor: FromDishka[GetAllTasksInteractor],
    filters: Annotated[TaskFilterParams, Depends()],
    sorting: Annotated[TaskSortParams, Depends()],
    session_token: Annotated[str | None, Cookie()] = None,
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
):
    if session_token is None:
        raise HTTPException(401, "Not authenticated")
    filters_dto = TaskSchemaMapper.to_filter_params_dto(filters)
    sorting_dto = TaskSchemaMapper.to_sorting_params_dto(sorting)
    return await interactor(session_token, filters_dto, sorting_dto, limit, offset)


@router.get("/me", response_model=list[TaskSchemaRead])
async def get_current_user_tasks(
    interactor: FromDishka[GetCurrentUserTasksInteractor],
    session_token: Annotated[str | None, Cookie()] = None,
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
):
    if session_token is None:
        raise HTTPException(401, "Not authenticated")
    return await interactor(session_token, limit, offset)


@router.get("/me/archived")
async def get_current_user_deleted_tasks(
    interactor: FromDishka[GetCurrentUserDeletedTasksInteractor],
    session_token: Annotated[str | None, Cookie()] = None,
):
    if session_token is None:
        raise HTTPException(401, "Not authenticated")
    return await interactor(session_token)


@router.get("/me/daily")
async def get_current_user_daily_tasks(
    interactor: FromDishka[GetCurrentUserDailyTasksInteractor],
    session_token: Annotated[str | None, Cookie()] = None,
):
    if session_token is None:
        raise HTTPException(401, "Not authenticated")
    return await interactor(session_token)


@router.get("/me/today")
async def get_current_user_todays_deadline_tasks(
    interactor: FromDishka[GetTodaysDeadlineInteractor],
    session_token: Annotated[str | None, Cookie()] = None,
):
    if session_token is None:
        raise HTTPException(401, "Not authenticated")
    return await interactor(session_token)


@router.get("/me/overdue")
async def get_current_user_overdue_tasks(
    interactor: FromDishka[GetOverdueTasksInteractor],
    session_token: Annotated[str | None, Cookie()] = None,
):
    if session_token is None:
        raise HTTPException(401, "Not authenticated")
    return await interactor(session_token)


@router.get("/me/{task_id}", response_model=TaskWithSkillsAndItemsSchemaRead)
async def get_current_user_task(
    task_id: UUID7,
    get_related_skills: bool,
    get_related_items: bool,
    interactor: FromDishka[GetCurrentUserTaskInteractor],
    session_token: Annotated[str | None, Cookie()] = None,
):
    if session_token is None:
        raise HTTPException(401, "Not authenticated")
    return await interactor(
        session_token, task_id, get_related_skills, get_related_items
    )


@router.post("/me", response_model=TaskShortSchema)
async def create_current_user_task(
    interactor: FromDishka[CreateCurrentUserTaskInteractor],
    data: TaskSchemaCreate,
    session_token: Annotated[str | None, Cookie()] = None,
):
    if session_token is None:
        raise HTTPException(401, "Not authenticated")
    dto = TaskSchemaMapper.to_create_dto(data)
    task = await interactor(session_token, dto)
    return task


@router.patch("/me/{task_id}/complete", response_model=TaskWithUserAndSkillsSchema)
async def complete_task(
    interactor: FromDishka[CompleteTaskInteractor],
    task_id: UUID7,
    session_token: Annotated[str | None, Cookie()] = None,
):
    if session_token is None:
        raise HTTPException(401, "Not authenticated")
    return await interactor(task_id, session_token)


@router.patch("/me/{task_id}/uncomplete", response_model=TaskWithUserAndSkillsSchema)
async def uncomplete_task(
    interactor: FromDishka[UncompleteTaskInteractor],
    task_id: UUID7,
    session_token: Annotated[str | None, Cookie()] = None,
):
    if session_token is None:
        raise HTTPException(401, "Not authenticated")
    return await interactor(task_id, session_token)


@router.patch("/me/{task_id}", response_model=TaskShortSchema)
async def patch_task(
    interactor: FromDishka[UpdateCurrentUserTaskInteractor],
    task_id: UUID7,
    data: TaskSchemaUpdate,
    session_token: Annotated[str | None, Cookie()] = None,
):
    if session_token is None:
        raise HTTPException(401, "Not authenticated")
    dto = TaskSchemaMapper.to_update_dto(data)
    return await interactor(task_id, dto, session_token)


@router.delete("/me/{task_id}", status_code=204)
async def delete_current_user_task(
    task_id: UUID7,
    interactor: FromDishka[DeleteCurrentUserTaskInteractor],
    session_token: Annotated[str | None, Cookie()] = None,
):
    if session_token is None:
        raise HTTPException(401, "Not authenticated")
    await interactor(session_token, task_id)

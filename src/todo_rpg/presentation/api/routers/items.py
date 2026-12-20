from typing import Annotated

from dishka.integrations.fastapi import DishkaRoute, FromDishka
from fastapi import APIRouter, Cookie, HTTPException, Query
from pydantic import UUID7

from todo_rpg.application.interactors import (
    AddCurrentUserItemRequirementInteractor,
    CreateCurrentUserItemInteractor,
    DeleteCurrentUserItemInteractor,
    DeleteCurrentUserSkillRequirementInteractor,
    DeleteItemInteractor,
    GetAllItemsInteractor,
    GetCurrentUserItemInteractor,
    GetCurrentUserItemsInteractor,
    GetItemInteractor,
    UpdateCurrentUserItemInteractor,
)
from todo_rpg.presentation.api.mappers import ItemSchemaMapper
from todo_rpg.presentation.api.schemas import (
    ItemSchemaCreate,
    ItemSchemaRead,
    ItemSchemaUpdate,
    ItemWithRequirementsSchema,
)

router = APIRouter(prefix="/items", route_class=DishkaRoute)


@router.get("", response_model=list[ItemSchemaRead])
async def get_all_items(
    interactor: FromDishka[GetAllItemsInteractor],
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    session_token: Annotated[str | None, Cookie()] = None,
):
    if session_token is None:
        raise HTTPException(401, "Not authenticated")
    return await interactor(limit, offset, session_token)


@router.get("/me", response_model=list[ItemSchemaRead])
async def get_current_user_items(
    interactor: FromDishka[GetCurrentUserItemsInteractor],
    include_deleted: bool = False,
    session_token: Annotated[str | None, Cookie()] = None,
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
):
    if session_token is None:
        raise HTTPException(401, "Not authenticated")
    return await interactor(session_token, limit, offset, include_deleted)


@router.post("/me", response_model=ItemSchemaRead)
async def create_current_user_item(
    data: ItemSchemaCreate,
    interactor: FromDishka[CreateCurrentUserItemInteractor],
    session_token: Annotated[str | None, Cookie()] = None,
):
    if session_token is None:
        raise HTTPException(401, "Not authenticated")
    dto = ItemSchemaMapper.to_create_dto(data)
    return await interactor(session_token, dto)


@router.get("/me/{item_id}", response_model=ItemWithRequirementsSchema)
async def get_current_user_item(
    item_id: UUID7,
    interactor: FromDishka[GetCurrentUserItemInteractor],
    session_token: Annotated[str | None, Cookie()] = None,
):
    if session_token is None:
        raise HTTPException(401, "Not authenticated")
    return await interactor(item_id, session_token)


@router.get("/{item_id}", response_model=ItemSchemaRead)
async def get_item(
    item_id: UUID7,
    interactor: FromDishka[GetItemInteractor],
    session_token: Annotated[str | None, Cookie()] = None,
):
    if session_token is None:
        raise HTTPException(401, "Not authenticated")
    return await interactor(item_id, session_token)


@router.patch("/me/{item_id}", response_model=ItemSchemaRead)
async def update_current_user_item(
    item_id: UUID7,
    interactor: FromDishka[UpdateCurrentUserItemInteractor],
    schema: ItemSchemaUpdate,
    session_token: Annotated[str | None, Cookie()] = None,
):
    if session_token is None:
        raise HTTPException(401, "Not authenticated")
    dto = ItemSchemaMapper.to_update_dto(schema)
    return await interactor(item_id, session_token, dto)


@router.delete("/me/{item_id}", status_code=204)
async def delete_current_user_item(
    item_id: UUID7,
    interactor: FromDishka[DeleteCurrentUserItemInteractor],
    session_token: Annotated[str | None, Cookie()] = None,
):
    if session_token is None:
        raise HTTPException(401, "Not authenticated")
    return await interactor(item_id, session_token)


@router.post("/me/{item_id}/requirements", response_model=ItemWithRequirementsSchema)
async def add_current_user_item_requirement(
    item_id: UUID7,
    skill_id: UUID7,
    requirement_lvl: int,
    interactor: FromDishka[AddCurrentUserItemRequirementInteractor],
    session_token: Annotated[str | None, Cookie()] = None,
):
    if session_token is None:
        raise HTTPException(401, "Not authenticated")
    return await interactor(item_id, skill_id, requirement_lvl, session_token)


@router.delete("/me/{item_id}/requirements/{skill_id}", status_code=204)
async def delete_current_user_item_requirement(
    item_id: UUID7,
    skill_id: UUID7,
    interactor: FromDishka[DeleteCurrentUserSkillRequirementInteractor],
    session_token: Annotated[str | None, Cookie()] = None,
):
    if session_token is None:
        raise HTTPException(401, "Not authenticated")
    return await interactor(item_id, skill_id, session_token)


@router.delete("/{item_id}", status_code=204)
async def delete_item(
    item_id: UUID7,
    interactor: FromDishka[DeleteItemInteractor],
    session_token: Annotated[str | None, Cookie()] = None,
):
    if session_token is None:
        raise HTTPException(401, "Not authenticated")
    return await interactor(item_id, session_token)

from dishka.integrations.fastapi import DishkaRoute, FromDishka
from fastapi import APIRouter, Query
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
):
    return await interactor(limit, offset)


@router.get("/me", response_model=list[ItemSchemaRead])
async def get_current_user_items(
    interactor: FromDishka[GetCurrentUserItemsInteractor],
    include_deleted: bool = False,
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
):
    return await interactor(limit, offset, include_deleted)


@router.post("/me", response_model=ItemSchemaRead)
async def create_current_user_item(
    data: ItemSchemaCreate,
    interactor: FromDishka[CreateCurrentUserItemInteractor],
):
    dto = ItemSchemaMapper.to_create_dto(data)
    return await interactor(dto)


@router.get("/me/{item_id}", response_model=ItemWithRequirementsSchema)
async def get_current_user_item(
    item_id: UUID7,
    interactor: FromDishka[GetCurrentUserItemInteractor],
):
    return await interactor(item_id)


@router.get("/{item_id}", response_model=ItemSchemaRead)
async def get_item(
    item_id: UUID7,
    interactor: FromDishka[GetItemInteractor],
):
    return await interactor(item_id)


@router.patch("/me/{item_id}", response_model=ItemSchemaRead)
async def update_current_user_item(
    item_id: UUID7,
    interactor: FromDishka[UpdateCurrentUserItemInteractor],
    schema: ItemSchemaUpdate,
):
    dto = ItemSchemaMapper.to_update_dto(schema)
    return await interactor(item_id, dto)


@router.delete("/me/{item_id}", status_code=204)
async def delete_current_user_item(
    item_id: UUID7,
    interactor: FromDishka[DeleteCurrentUserItemInteractor],
):
    return await interactor(item_id)


@router.post("/me/{item_id}/requirements", response_model=ItemWithRequirementsSchema)
async def add_current_user_item_requirement(
    item_id: UUID7,
    skill_id: UUID7,
    interactor: FromDishka[AddCurrentUserItemRequirementInteractor],
    requirement_lvl: int = Query(default=0, ge=0),
):
    return await interactor(item_id, skill_id, requirement_lvl)


@router.delete("/me/{item_id}/requirements/{skill_id}", status_code=204)
async def delete_current_user_item_requirement(
    item_id: UUID7,
    skill_id: UUID7,
    interactor: FromDishka[DeleteCurrentUserSkillRequirementInteractor],
):
    return await interactor(item_id, skill_id)


@router.delete("/{item_id}", status_code=204)
async def delete_item(
    item_id: UUID7,
    interactor: FromDishka[DeleteItemInteractor],
):
    return await interactor(item_id)

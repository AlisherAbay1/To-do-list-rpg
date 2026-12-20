from typing import Annotated
from uuid import UUID

from dishka.integrations.fastapi import DishkaRoute, FromDishka
from fastapi import APIRouter, Cookie, HTTPException, Query

from todo_rpg.application.interactors import (
    DeleteCurrentUserInventoryItemInteractor,
    GetCurrentUserInventoryItemByIdInteractor,
    GetCurrentUserInventoryItemsInteractor,
    UseCurrentUserInventoryItemInteractor,
)
from todo_rpg.presentation.api.schemas import (
    InventoryShortSchemaRead,
    InventoryShortWithItemSchemaRead,
)

router = APIRouter(prefix="/inventory", route_class=DishkaRoute)


@router.get("/me", response_model=list[InventoryShortSchemaRead])
async def get_current_user_inventory_items(
    interactor: FromDishka[GetCurrentUserInventoryItemsInteractor],
    session_token: Annotated[str | None, Cookie()] = None,
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
):
    if session_token is None:
        raise HTTPException(401, "Not authenticated")
    return await interactor(session_token, limit, offset)


@router.get("/me/{inventory_item_id}", response_model=InventoryShortWithItemSchemaRead)
async def get_current_user_inventory_item_by_id(
    interactor: FromDishka[GetCurrentUserInventoryItemByIdInteractor],
    inventory_item_id: UUID,
    session_token: Annotated[str | None, Cookie()] = None,
):
    if session_token is None:
        raise HTTPException(401, "Not authenticated")
    return await interactor(session_token, inventory_item_id)


@router.post(
    "/me/{inventory_item_id}/use", response_model=InventoryShortWithItemSchemaRead
)
async def use_current_user_inventory_item_by_id(
    interactor: FromDishka[UseCurrentUserInventoryItemInteractor],
    inventory_item_id: UUID,
    session_token: Annotated[str | None, Cookie()] = None,
):
    if session_token is None:
        raise HTTPException(401, "Not authenticated")
    return await interactor(session_token, inventory_item_id)


@router.delete("/me/{inventory_item_id}", status_code=204)
async def delete_current_user_inventory_item(
    inventory_item_id: UUID,
    interactor: FromDishka[DeleteCurrentUserInventoryItemInteractor],
    session_token: Annotated[str | None, Cookie()] = None,
):
    if session_token is None:
        raise HTTPException(401, "Not authenticated")
    return await interactor(inventory_item_id, session_token)

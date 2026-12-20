from typing import Annotated
from uuid import UUID

from dishka.integrations.fastapi import DishkaRoute, FromDishka
from fastapi import APIRouter, Cookie, HTTPException, Query

from todo_rpg.application.interactors import (
    BuyCurrentUserShopListingInteractor,
    CreateCurrentUserShopListingInteractor,
    DeleteCurrentUserShopListingInteractor,
    GetCurrentUserShopListingByIdInteractor,
    GetCurrentUserShopListingsInteractor,
    UpdateCurrentUserShopListingInteractor,
)
from todo_rpg.presentation.api.mappers import ShopSchemaMapper
from todo_rpg.presentation.api.schemas import (
    ShopListingSchemaCreate,
    ShopListingSchemaUpdate,
    ShopListingShortSchemaRead,
    ShopListingShortWithFitRequirementsSchema,
    ShopListingShortWithShortInventoryItemSchema,
)

router = APIRouter(prefix="/shop", route_class=DishkaRoute)


@router.get("/me", response_model=list[ShopListingShortSchemaRead])
async def get_current_user_shop_listings(
    interactor: FromDishka[GetCurrentUserShopListingsInteractor],
    session_token: Annotated[str | None, Cookie()] = None,
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
):
    if session_token is None:
        raise HTTPException(401, "Not authenticated")
    return await interactor(session_token, limit, offset)


@router.get(
    "/me/{shop_listing_id}", response_model=ShopListingShortWithFitRequirementsSchema
)
async def get_current_user_shop_listing_by_id(
    interactor: FromDishka[GetCurrentUserShopListingByIdInteractor],
    shop_listing_id: UUID,
    session_token: Annotated[str | None, Cookie()] = None,
):
    if session_token is None:
        raise HTTPException(401, "Not authenticated")
    return await interactor(session_token, shop_listing_id)


@router.post("/me", response_model=ShopListingShortSchemaRead)
async def create_current_user_shop_listing(
    interactor: FromDishka[CreateCurrentUserShopListingInteractor],
    schema: ShopListingSchemaCreate,
    session_token: Annotated[str | None, Cookie()] = None,
):
    if session_token is None:
        raise HTTPException(401, "Not authenticated")
    dto = ShopSchemaMapper.to_create_dto(schema)
    return await interactor(session_token, dto)


@router.patch(
    "/me/{shop_listing_id}/buy",
    response_model=ShopListingShortWithShortInventoryItemSchema,
)
async def buy_current_user_shop_listing(
    interactor: FromDishka[BuyCurrentUserShopListingInteractor],
    shop_listing_id: UUID,
    session_token: Annotated[str | None, Cookie()] = None,
):
    if session_token is None:
        raise HTTPException(401, "Not authenticated")
    return await interactor(session_token, shop_listing_id)


@router.patch("/me/{shop_listing_id}", response_model=ShopListingShortSchemaRead)
async def update_current_user_shop_listing(
    shop_listing_id: UUID,
    interactor: FromDishka[UpdateCurrentUserShopListingInteractor],
    schema: ShopListingSchemaUpdate,
    session_token: Annotated[str | None, Cookie()] = None,
):
    if session_token is None:
        raise HTTPException(401, "Not authenticated")
    dto = ShopSchemaMapper.to_update_dto(schema)
    return await interactor(shop_listing_id, session_token, dto)


@router.delete("/me/{shop_listing_id}", status_code=204)
async def delete_current_user_shop_listing(
    shop_listing_id: UUID,
    interactor: FromDishka[DeleteCurrentUserShopListingInteractor],
    session_token: Annotated[str | None, Cookie()] = None,
):
    if session_token is None:
        raise HTTPException(401, "Not authenticated")
    return await interactor(shop_listing_id, session_token)

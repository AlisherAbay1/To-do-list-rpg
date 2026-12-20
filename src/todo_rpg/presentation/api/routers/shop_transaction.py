from typing import Annotated
from uuid import UUID

from dishka.integrations.fastapi import DishkaRoute, FromDishka
from fastapi import APIRouter, Cookie, Depends, HTTPException, Query

from todo_rpg.application.interactors import (
    CancelTransactionInteractor,
    GetShopTransactionsInteractor,
)
from todo_rpg.presentation.api.mappers import ShopTransactionSchemaMapper
from todo_rpg.presentation.api.schemas import (
    ShopTransactionFilters,
    ShopTransactionSchemaRead,
)

router = APIRouter(prefix="/shop_transactions", route_class=DishkaRoute)


@router.get("/me", response_model=list[ShopTransactionSchemaRead])
async def get_shop_transactions(
    interactor: FromDishka[GetShopTransactionsInteractor],
    filters: Annotated[ShopTransactionFilters, Depends()],
    session_token: Annotated[str | None, Cookie()] = None,
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
):
    if session_token is None:
        raise HTTPException(401, "Not authenticated")
    filters_dto = ShopTransactionSchemaMapper.to_filters_dto(filters)
    return await interactor(session_token, limit, offset, filters_dto)


@router.delete("/me/{shop_transaction_id}", status_code=204)
async def cancel_transacton(
    interactor: FromDishka[CancelTransactionInteractor],
    shop_transaction_id: UUID,
    session_token: Annotated[str | None, Cookie()] = None,
):
    if session_token is None:
        raise HTTPException(401, "Not authenticated")
    return await interactor(session_token, shop_transaction_id)

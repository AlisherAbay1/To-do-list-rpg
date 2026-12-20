from dishka.integrations.fastapi import DishkaRoute, FromDishka
from fastapi import APIRouter, Query
from pydantic import UUID7

from todo_rpg.application.interactors import (
    CreateCurrentUserRankInteractor,
    DeleteCurrentUserRankInteractor,
    GetCurrentUserRankInteractor,
    GetCurrentUserRanksInteractor,
    UpdateCurrentUserRankInteractor,
)
from todo_rpg.presentation.api.mappers import UserRankSchemaMapper
from todo_rpg.presentation.api.schemas import (
    UserRankSchemaCreate,
    UserRankSchemaRead,
    UserRankSchemaUpdate,
)

router = APIRouter(prefix="/ranks", route_class=DishkaRoute)


@router.get("/me", response_model=list[UserRankSchemaRead])
async def get_current_user_ranks(
    interactor: FromDishka[GetCurrentUserRanksInteractor],
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
):
    return await interactor(limit, offset)


@router.get("/me/{user_rank_id}", response_model=UserRankSchemaRead)
async def get_current_user_rank(
    interactor: FromDishka[GetCurrentUserRankInteractor],
    user_rank_id: UUID7,
):
    return await interactor(user_rank_id)


@router.post("/me", response_model=UserRankSchemaRead)
async def create_current_user_rank(
    interactor: FromDishka[CreateCurrentUserRankInteractor],
    schema: UserRankSchemaCreate,
):
    dto = UserRankSchemaMapper.to_create_dto(schema)
    return await interactor(dto)


@router.patch("/me/{user_rank_id}", response_model=UserRankSchemaRead)
async def update_current_user_rank(
    interactor: FromDishka[UpdateCurrentUserRankInteractor],
    schema: UserRankSchemaUpdate,
    user_rank_id: UUID7,
):
    dto = UserRankSchemaMapper.to_update_dto(schema)
    return await interactor(user_rank_id, dto)


@router.delete("/me/{user_rank_id}", status_code=204)
async def delete_current_user_rank(
    user_rank_id: UUID7,
    interactor: FromDishka[DeleteCurrentUserRankInteractor],
):
    await interactor(user_rank_id)

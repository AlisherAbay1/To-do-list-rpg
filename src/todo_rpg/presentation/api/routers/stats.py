from dishka.integrations.fastapi import DishkaRoute, FromDishka
from fastapi import APIRouter

from todo_rpg.application.interactors import GetStatsOverviewInteractor

router = APIRouter(prefix="/stats", route_class=DishkaRoute)


@router.get("/overview")
async def get_stats_overview(
    interactor: FromDishka[GetStatsOverviewInteractor],
):
    return await interactor()

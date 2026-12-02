from dishka.integrations.taskiq import FromDishka, inject

from todo_rpg.application.interactors import (
    ClearExpiredSkillsInteractor,
    ClearExpiredTasksInteractor,
)
from todo_rpg.infrastructure.broker import broker


@broker.task(schedule=[{"cron": "0 3 * * *"}])
@inject(patch_module=True)
async def cleanup_expired_skills_task(
    interactor: FromDishka[ClearExpiredSkillsInteractor],
):
    await interactor()


@broker.task(schedule=[{"cron": "0 3 * * *"}])
@inject(patch_module=True)
async def cleanup_expired_tasks_task(
    interactor: FromDishka[ClearExpiredTasksInteractor],
):
    await interactor()

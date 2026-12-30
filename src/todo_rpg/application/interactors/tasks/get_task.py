from uuid import UUID

from todo_rpg.application.dto import TaskWithSkillsAndItemsDTO
from todo_rpg.application.exceptions import TaskNotFoundError
from todo_rpg.application.interfaces import (
    IdProviderProtocol,
    ItemRepositoryProtocol,
    SkillRepositoryProtocol,
    TaskRepositoryProtocol,
)
from todo_rpg.application.mappers import ExtendedTaskMapper


class GetCurrentUserTaskInteractor:
    def __init__(
        self,
        task_repo: TaskRepositoryProtocol,
        skill_repo: SkillRepositoryProtocol,
        item_repo: ItemRepositoryProtocol,
        id_provider: IdProviderProtocol,
    ) -> None:
        self.task_repo = task_repo
        self.skill_repo = skill_repo
        self.item_repo = item_repo
        self.id_provider = id_provider

    async def __call__(
        self,
        task_id: UUID,
        get_related_skills: bool,
        get_related_items: bool,
    ) -> TaskWithSkillsAndItemsDTO:
        user_id = await self.id_provider.get_current_user_id()
        task = await self.task_repo.get_task_by_id(task_id, user_id)
        if task is None:
            raise TaskNotFoundError()
        if get_related_skills:
            skills = await self.skill_repo.get_skills_by_task_id(task_id, user_id)
        else:
            skills = []
        if get_related_items:
            items = await self.item_repo.get_items_by_task_id(task_id, user_id)
        else:
            items = []

        return ExtendedTaskMapper.to_dto_with_skills_and_items(task, skills, items)

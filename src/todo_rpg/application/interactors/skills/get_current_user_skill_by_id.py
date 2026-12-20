from uuid import UUID

from todo_rpg.application.dto import SkillWithTasksAndNextLvlXpDTO
from todo_rpg.application.exceptions import (
    AccessDeniedError,
    SkillNotFoundError,
)
from todo_rpg.application.interfaces import (
    IdProviderProtocol,
    SkillRepositoryProtocol,
    TaskRepositoryProtocol,
)
from todo_rpg.application.mappers import ExtendedSkillMapper


class GetCurrentUserSkillInteractor:
    def __init__(
        self,
        skill_repo: SkillRepositoryProtocol,
        task_repo: TaskRepositoryProtocol,
        id_provider: IdProviderProtocol,
    ) -> None:
        self.skill_repo = skill_repo
        self.task_repo = task_repo
        self.id_provider = id_provider

    async def __call__(
        self, skill_id: UUID, get_related_tasks: bool
    ) -> SkillWithTasksAndNextLvlXpDTO:
        user_id = await self.id_provider.get_current_user_id()
        skill = await self.skill_repo.get_skill_by_id(skill_id)
        if skill is None:
            raise SkillNotFoundError()
        if skill.user_id != user_id:
            raise AccessDeniedError()

        if get_related_tasks:
            tasks = await self.task_repo.get_tasks_by_skill_id(skill_id, user_id)
        else:
            tasks = []
        dto = ExtendedSkillMapper.to_with_tasks_and_next_lvl_xp_dto(skill, tasks)
        return dto

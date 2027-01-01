from uuid import UUID

from todo_rpg.application.dto import TaskWithUserAndSkillsDTO
from todo_rpg.application.exceptions import (
    TaskNotFoundError,
    UserNotFoundError,
)
from todo_rpg.application.interfaces import (
    IdProviderProtocol,
    SkillRepositoryProtocol,
    TaskRepositoryProtocol,
    UoWProtocol,
    UserRepositoryProtocol,
)
from todo_rpg.application.mappers import ExtendedTaskMapper
from todo_rpg.domain import TaskHistory


class CompleteTaskInteractor:
    def __init__(
        self,
        task_repo: TaskRepositoryProtocol,
        user_repo: UserRepositoryProtocol,
        skill_repo: SkillRepositoryProtocol,
        id_provider: IdProviderProtocol,
        uow: UoWProtocol,
    ) -> None:
        self.task_repo = task_repo
        self.user_repo = user_repo
        self.skill_repo = skill_repo
        self.id_provider = id_provider
        self.uow = uow

    async def __call__(self, task_id: UUID) -> TaskWithUserAndSkillsDTO:
        user_id = await self.id_provider.get_current_user_id()
        task = await self.task_repo.get_task_by_id(task_id, user_id)
        if task is None:
            raise TaskNotFoundError()

        user = await self.user_repo.get_user(user_id)

        if user is None:
            raise UserNotFoundError()

        task.complete()
        rewards = task.calculate_task_rewards()

        skills = await self.skill_repo.get_skills_by_task_id_for_update(
            task_id, user_id
        )

        for skill in skills:
            skill.apply_reward(rewards.xp)
        user.apply_rewards(rewards.xp, rewards.gold)

        task_history = TaskHistory(
            user_id=task.user_id,
            task_id=task.id,
            title=task.title,
            xp_earned=rewards.xp,
            gold_earned=rewards.gold,
        )
        task_history.skills.extend(skills)

        self.uow.add(task_history)

        dto = ExtendedTaskMapper.to_dto_with_skills_and_user(task, user, skills)

        await self.uow.commit()
        return dto

from uuid import UUID

from todo_rpg.application.dto import TaskDTO, TaskUpdateDTO
from todo_rpg.application.exceptions import (
    AccessDeniedError,
    TaskCategoryNotFoundError,
    TaskNotFoundError,
)
from todo_rpg.application.interfaces import (
    IdProviderProtocol,
    TaskCategoriesRepositoryProtocol,
    TaskRepositoryProtocol,
    UoWProtocol,
)
from todo_rpg.application.mappers.common import TaskMapper
from todo_rpg.domain.sentinel_types import Unset


class UpdateCurrentUserTaskInteractor:
    def __init__(
        self,
        repo: TaskRepositoryProtocol,
        task_category_repo: TaskCategoriesRepositoryProtocol,
        id_provider: IdProviderProtocol,
        uow: UoWProtocol,
    ) -> None:
        self.repo = repo
        self.task_category_repo = task_category_repo
        self.id_provider = id_provider
        self.uow = uow

    async def __call__(self, task_id: UUID, dto: TaskUpdateDTO) -> TaskDTO:
        user_id = await self.id_provider.get_current_user_id()

        if dto.category_id is not None and not isinstance(dto.category_id, Unset):
            task_category = await self.task_category_repo.get_task_category_by_id(
                dto.category_id
            )
            if task_category is None:
                raise TaskCategoryNotFoundError()
            if task_category.user_id != user_id:
                raise AccessDeniedError()

        task = await self.repo.get_task_by_id(task_id, user_id)
        if task is None:
            raise TaskNotFoundError()

        if not isinstance(dto.title, Unset) and dto.title is not None:
            task.title = dto.title
        if not isinstance(dto.description, Unset):
            task.description = dto.description
        if not isinstance(dto.category_id, Unset):
            task.category_id = dto.category_id
        if not isinstance(dto.repeat_limit, Unset):
            task.repeat_limit = dto.repeat_limit
        if not isinstance(dto.repeat_frequency, Unset):
            task.repeat_frequency = dto.repeat_frequency
        if not isinstance(dto.deadline, Unset):
            task.deadline = dto.deadline
        if not isinstance(dto.type, Unset) and dto.type is not None:
            task.type = dto.type
        if not isinstance(dto.difficulty, Unset):
            task.difficulty = dto.difficulty
        if not isinstance(dto.priority, Unset):
            task.priority = dto.priority
        if not isinstance(dto.custom_xp_reward, Unset):
            task.custom_xp_reward = dto.custom_xp_reward
        if not isinstance(dto.custom_gold_reward, Unset):
            task.custom_gold_reward = dto.custom_gold_reward
        if not isinstance(dto.deleted, Unset) and dto.deleted is not None:
            task.deleted = dto.deleted

        new_dto = TaskMapper.to_dto(task)
        await self.uow.commit()
        return new_dto

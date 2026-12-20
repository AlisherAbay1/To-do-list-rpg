from uuid import UUID

from todo_rpg.application.dto import TaskCategoryDTO, UpdateTaskCategoryDTO
from todo_rpg.application.exceptions import (
    AccessDeniedError,
    TaskCategoryNotFoundError,
)
from todo_rpg.application.interfaces import (
    IdProviderProtocol,
    TaskCategoriesRepositoryProtocol,
    UoWProtocol,
)
from todo_rpg.application.mappers.common import TaskCategoriesMapper
from todo_rpg.domain.sentinel_types import Unset


class UpdateCurrentUserTaskCategoryInteractor:
    def __init__(
        self,
        repo: TaskCategoriesRepositoryProtocol,
        id_provider: IdProviderProtocol,
        uow: UoWProtocol,
    ) -> None:
        self.repo = repo
        self.id_provider = id_provider
        self.uow = uow

    async def __call__(
        self, task_category_id: UUID, dto: UpdateTaskCategoryDTO
    ) -> TaskCategoryDTO:
        user_id = await self.id_provider.get_current_user_id()
        task_category = await self.repo.get_task_category_by_id(task_category_id)
        if task_category is None:
            raise TaskCategoryNotFoundError()
        if task_category.user_id != user_id:
            raise AccessDeniedError()

        if not isinstance(dto.title, Unset) and dto.title is not None:
            task_category.title = dto.title
        if not isinstance(dto.color, Unset) and dto.color is not None:
            task_category.color = dto.color

        output_dto = TaskCategoriesMapper.to_dto(task_category)
        await self.uow.commit()
        return output_dto

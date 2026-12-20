from uuid import UUID

from todo_rpg.application.dto import TaskCategoryWithTasksDTO
from todo_rpg.application.exceptions import (
    AccessDeniedError,
    TaskCategoryNotFoundError,
)
from todo_rpg.application.interfaces import (
    IdProviderProtocol,
    TaskCategoriesRepositoryProtocol,
    TaskRepositoryProtocol,
)
from todo_rpg.application.mappers import ExtendedTaskCategoriesMapper


class GetCurrentUserTaskCategoryByIdInteractor:
    def __init__(
        self,
        task_category_repo: TaskCategoriesRepositoryProtocol,
        task_repo: TaskRepositoryProtocol,
        id_provider: IdProviderProtocol,
    ) -> None:
        self.task_category_repo = task_category_repo
        self.task_repo = task_repo
        self.id_provider = id_provider

    async def __call__(
        self, task_category_id: UUID, get_tasks: bool
    ) -> TaskCategoryWithTasksDTO:
        user_id = await self.id_provider.get_current_user_id()
        task_category = await self.task_category_repo.get_task_category_by_id(
            task_category_id
        )
        if task_category is None:
            raise TaskCategoryNotFoundError()
        if task_category.user_id != user_id:
            raise AccessDeniedError()
        if get_tasks:
            tasks = await self.task_repo.get_tasks_by_category_id(
                task_category_id, user_id
            )
        else:
            tasks = []
        dto = ExtendedTaskCategoriesMapper.to_dto_with_tasks(task_category, tasks)
        return dto

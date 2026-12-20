from todo_rpg.application.dto import TaskCategoryDTO
from todo_rpg.application.exceptions import (
    AccessDeniedError,
    UserNotFoundError,
)
from todo_rpg.application.interfaces import (
    IdProviderProtocol,
    TaskCategoriesRepositoryProtocol,
    UserRepositoryProtocol,
)
from todo_rpg.application.mappers.common import TaskCategoriesMapper


class GetAllTaskCategoriesInteractor:
    def __init__(
        self,
        task_categories_repo: TaskCategoriesRepositoryProtocol,
        user_repo: UserRepositoryProtocol,
        id_provider: IdProviderProtocol,
    ) -> None:
        self.task_categories_repo = task_categories_repo
        self.user_repo = user_repo
        self.id_provider = id_provider

    async def __call__(self, limit: int, offset: int) -> list[TaskCategoryDTO]:
        user_id = await self.id_provider.get_current_user_id()
        user = await self.user_repo.get_user(user_id)
        if user is None:
            raise UserNotFoundError()
        if not user.is_admin:
            raise AccessDeniedError()
        task_categories = await self.task_categories_repo.get_all_task_categories(
            limit, offset
        )
        return TaskCategoriesMapper.to_list_dto(task_categories)

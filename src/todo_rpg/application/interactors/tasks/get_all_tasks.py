from todo_rpg.application.dto import (
    TaskDetailDTO,
    TaskFilterParamsDTO,
    TaskSortParamsDTO,
)
from todo_rpg.application.exceptions import (
    AccessDeniedError,
    UserNotFoundError,
)
from todo_rpg.application.interfaces import (
    IdProviderProtocol,
    TaskRepositoryProtocol,
    UserRepositoryProtocol,
)
from todo_rpg.application.mappers import TaskMapper


class GetAllTasksInteractor:
    def __init__(
        self,
        task_repo: TaskRepositoryProtocol,
        user_repo: UserRepositoryProtocol,
        id_provider: IdProviderProtocol,
    ) -> None:
        self.task_repo = task_repo
        self.user_repo = user_repo
        self.id_provider = id_provider

    async def __call__(
        self,
        filters: TaskFilterParamsDTO,
        sorting: TaskSortParamsDTO,
        limit: int,
        offset: int,
    ) -> list[TaskDetailDTO]:
        user_id = await self.id_provider.get_current_user_id()
        user = await self.user_repo.get_user(user_id)
        if user is None:
            raise UserNotFoundError()
        if not user.is_admin:
            raise AccessDeniedError()
        tasks = await self.task_repo.get_all_tasks(filters, sorting, limit, offset)
        dtos = TaskMapper.to_list_detail_dto(tasks)
        return dtos

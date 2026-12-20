from todo_rpg.application.dto import TaskDetailDTO
from todo_rpg.application.interfaces import (
    IdProviderProtocol,
    TaskRepositoryProtocol,
)
from todo_rpg.application.mappers.common import TaskMapper


class GetCurrentUserTasksInteractor:
    def __init__(
        self, repo: TaskRepositoryProtocol, id_provider: IdProviderProtocol
    ) -> None:
        self.repo = repo
        self.id_provider = id_provider

    async def __call__(self, limit: int, offset: int) -> list[TaskDetailDTO]:
        user_id = await self.id_provider.get_current_user_id()
        tasks = await self.repo.get_tasks_by_user_id(user_id, limit, offset)
        return TaskMapper.to_list_detail_dto(tasks)

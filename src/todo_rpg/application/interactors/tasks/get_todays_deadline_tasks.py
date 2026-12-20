from todo_rpg.application.dto import TaskDTO
from todo_rpg.application.interfaces import (
    IdProviderProtocol,
    TaskRepositoryProtocol,
)
from todo_rpg.application.mappers.common import TaskMapper


class GetTodaysDeadlineInteractor:
    def __init__(
        self, repo: TaskRepositoryProtocol, id_provider: IdProviderProtocol
    ) -> None:
        self.repo = repo
        self.id_provider = id_provider

    async def __call__(self) -> list[TaskDTO]:
        user_id = await self.id_provider.get_current_user_id()
        tasks = await self.repo.get_todays_deadline_tasks_by_user_id(user_id)
        dtos = TaskMapper.to_list_dto(tasks)
        return dtos

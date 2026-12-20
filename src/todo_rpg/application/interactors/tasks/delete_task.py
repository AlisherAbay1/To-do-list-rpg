from uuid import UUID

from todo_rpg.application.exceptions import TaskNotFoundError
from todo_rpg.application.interfaces import (
    IdProviderProtocol,
    TaskRepositoryProtocol,
    UoWProtocol,
)


class DeleteCurrentUserTaskInteractor:
    def __init__(
        self,
        repo: TaskRepositoryProtocol,
        id_provider: IdProviderProtocol,
        uow: UoWProtocol,
    ) -> None:
        self.repo = repo
        self.id_provider = id_provider
        self.uow = uow

    async def __call__(self, task_id: UUID) -> None:
        user_id = await self.id_provider.get_current_user_id()
        task = await self.repo.get_task_by_id(task_id, user_id)
        if task is None:
            raise TaskNotFoundError()
        task.delete()
        await self.uow.commit()

from todo_rpg.application.interfaces import TaskRepositoryProtocol, UoWProtocol


class ClearExpiredTasksInteractor:
    def __init__(self, repo: TaskRepositoryProtocol, uow: UoWProtocol) -> None:
        self.repo = repo
        self.uow = uow

    async def __call__(self) -> None:
        await self.repo.delete_all_tasks_deleted_more_than_year_ago()
        await self.uow.commit()

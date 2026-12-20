from todo_rpg.application.dto import CreateTaskCategoryDTO, TaskCategoryDTO
from todo_rpg.application.interfaces import (
    IdProviderProtocol,
    UoWProtocol,
)
from todo_rpg.application.mappers.common import TaskCategoriesMapper
from todo_rpg.domain import TaskCategory


class CreateCurrentUserTaskCategoryInteractor:
    def __init__(self, id_provider: IdProviderProtocol, uow: UoWProtocol) -> None:
        self.id_provider = id_provider
        self.uow = uow

    async def __call__(self, dto: CreateTaskCategoryDTO) -> TaskCategoryDTO:
        user_id = await self.id_provider.get_current_user_id()
        task_category = TaskCategory(user_id=user_id, title=dto.title, color=dto.color)
        output_dto = TaskCategoriesMapper.to_dto(task_category)
        self.uow.add(task_category)
        await self.uow.commit()
        return output_dto

from todo_rpg.application.dto import TaskCreateDTO, TaskDTO
from todo_rpg.application.exceptions import (
    AccessDeniedError,
    TaskCategoryNotFoundError,
)
from todo_rpg.application.interfaces import (
    IdProviderProtocol,
    ItemRepositoryProtocol,
    SkillRepositoryProtocol,
    TaskCategoriesRepositoryProtocol,
    TaskRepositoryProtocol,
    UoWProtocol,
)
from todo_rpg.application.mappers.common import TaskMapper
from todo_rpg.domain import Task


class CreateCurrentUserTaskInteractor:
    def __init__(
        self,
        task_repo: TaskRepositoryProtocol,
        task_category_repo: TaskCategoriesRepositoryProtocol,
        skill_repo: SkillRepositoryProtocol,
        item_repo: ItemRepositoryProtocol,
        id_provider: IdProviderProtocol,
        uow: UoWProtocol,
    ) -> None:
        self.task_repo = task_repo
        self.task_category_repo = task_category_repo
        self.skill_repo = skill_repo
        self.item_repo = item_repo
        self.id_provider = id_provider
        self.uow = uow

    async def __call__(self, dto: TaskCreateDTO) -> TaskDTO:
        user_id = await self.id_provider.get_current_user_id()
        if dto.category_id is not None:
            task_category = await self.task_category_repo.get_task_category_by_id(
                dto.category_id
            )
            if task_category is None:
                raise TaskCategoryNotFoundError()
            if task_category.user_id != user_id:
                raise AccessDeniedError()

        task = Task(
            user_id=user_id,
            title=dto.title,
            description=dto.description,
            category_id=dto.category_id,
            repeat_limit=dto.repeat_limit,
            repeat_frequency=dto.repeat_frequency,
            deadline=dto.deadline,
            type=dto.type,
            difficulty=dto.difficulty,
            priority=dto.priority,
            custom_xp_reward=dto.custom_xp_reward,
            custom_gold_reward=dto.custom_gold_reward,
        )

        skill_ids = await self.skill_repo.filter_owned_skill_ids(
            dto.related_skills, user_id
        )
        item_ids = await self.item_repo.filter_owned_item_ids(
            dto.related_items, user_id
        )

        self.uow.add(task)
        await self.uow.flush()

        self.task_repo.add_related_skills(task.id, skill_ids)
        self.task_repo.add_related_items(task.id, item_ids)

        output_dto = TaskMapper.to_dto(task)

        await self.uow.commit()

        return output_dto

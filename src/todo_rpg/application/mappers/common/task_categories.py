from collections.abc import Sequence

from todo_rpg.application.dto import TaskCategoryDTO
from todo_rpg.domain import TaskCategory


class TaskCategoriesMapper:
    @staticmethod
    def to_dto(domain: TaskCategory) -> TaskCategoryDTO:
        task_categories = TaskCategoryDTO(
            id=domain.id, user_id=domain.user_id, title=domain.title, color=domain.color
        )
        return task_categories

    @staticmethod
    def to_list_dto(domains: Sequence[TaskCategory]) -> list[TaskCategoryDTO]:
        return [TaskCategoriesMapper.to_dto(domain) for domain in domains]

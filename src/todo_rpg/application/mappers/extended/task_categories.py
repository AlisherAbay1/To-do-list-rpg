from collections.abc import Sequence

from todo_rpg.application.dto import TaskCategoryWithTasksDTO
from todo_rpg.application.mappers.common import TaskMapper
from todo_rpg.domain import Task, TaskCategory


class ExtendedTaskCategoriesMapper:
    @staticmethod
    def to_dto_with_tasks(
        domain: TaskCategory, task_domains: Sequence[Task]
    ) -> TaskCategoryWithTasksDTO:
        dto = TaskCategoryWithTasksDTO(
            id=domain.id,
            user_id=domain.user_id,
            title=domain.title,
            color=domain.color,
            tasks=TaskMapper.to_list_detail_dto(task_domains),
        )
        return dto

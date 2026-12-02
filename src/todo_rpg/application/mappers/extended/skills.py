from collections.abc import Sequence

from todo_rpg.application.dto import SkillWithTasksAndNextLvlXpDTO
from todo_rpg.application.mappers import TaskMapper
from todo_rpg.domain import Skill, Task


class ExtendedSkillMapper:
    @staticmethod
    def to_with_tasks_and_next_lvl_xp_dto(
        domain: Skill, task_domains: Sequence[Task]
    ) -> SkillWithTasksAndNextLvlXpDTO:
        dto = SkillWithTasksAndNextLvlXpDTO(
            id=domain.id,
            user_id=domain.user_id,
            title=domain.title,
            description=domain.description,
            icon=domain.icon,
            lvl=domain.lvl,
            xp=domain.xp,
            deleted=domain.deleted,
            deleted_at=domain.deleted_at,
            xp_for_next_lvl=domain.calculate_xp_for_next_lvl(domain.xp),
            tasks=TaskMapper.to_list_dto(task_domains),
        )
        return dto

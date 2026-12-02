from collections.abc import Sequence

from todo_rpg.application.dto import (
    SkillShortDTO,
    StatsOverviewDTO,
    TaskStatsDTO,
    UserStatsDTO,
)
from todo_rpg.domain import Skill, User


class StatsMapper:
    @staticmethod
    def to_dto(
        user: User,
        total_completed: int | None,
        completed_today: int | None,
        completed_this_week: int | None,
        overdue_count: int | None,
        skills: Sequence[Skill],
    ) -> StatsOverviewDTO:

        dto = StatsOverviewDTO(
            user=UserStatsDTO(
                lvl=user.lvl,
                xp=user.xp,
                xp_to_next_level=user.calculate_xp_for_next_lvl(user.xp),
                gold=user.gold,
            ),
            tasks=TaskStatsDTO(
                total_completed=total_completed or 0,
                completed_today=completed_today or 0,
                completed_this_week=completed_this_week or 0,
                overdue_count=overdue_count or 0,
            ),
            skills=[
                SkillShortDTO(
                    id=skill.id,
                    title=skill.title,
                    description=skill.description,
                    icon=skill.icon,
                    lvl=skill.lvl,
                    xp=skill.xp,
                )
                for skill in skills
            ],
        )
        return dto

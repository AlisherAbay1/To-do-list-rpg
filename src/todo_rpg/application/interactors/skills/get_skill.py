from uuid import UUID

from todo_rpg.application.dto import SkillDTO
from todo_rpg.application.exceptions import (
    AccessDeniedError,
    SkillNotFoundError,
    UserNotFoundError,
)
from todo_rpg.application.interfaces import (
    IdProviderProtocol,
    SkillRepositoryProtocol,
    UserRepositoryProtocol,
)
from todo_rpg.application.mappers.common import SkillMapper


class GetSkillInteractor:
    def __init__(
        self,
        skill_repo: SkillRepositoryProtocol,
        user_repo: UserRepositoryProtocol,
        id_provider: IdProviderProtocol,
    ) -> None:
        self.skill_repo = skill_repo
        self.user_repo = user_repo
        self.id_provider = id_provider

    async def __call__(self, skill_id: UUID) -> SkillDTO:
        user_id = await self.id_provider.get_current_user_id()
        user = await self.user_repo.get_user(user_id)
        if user is None:
            raise UserNotFoundError()
        if not user.is_admin:
            raise AccessDeniedError()
        skill = await self.skill_repo.get_skill_by_id(skill_id)
        if skill is None:
            raise SkillNotFoundError()
        dto = SkillMapper.to_dto(skill)
        return dto

from uuid import UUID

from todo_rpg.application.dto import SkillDTO
from todo_rpg.application.exceptions import (
    AccessDeniedError,
    SessionNotFoundError,
    SkillNotFoundError,
    UserNotFoundError,
)
from todo_rpg.application.interfaces import (
    SessionRepositoryProtocol,
    SkillRepositoryProtocol,
    UserRepositoryProtocol,
)
from todo_rpg.application.mappers.common import SkillMapper


class GetSkillInteractor:
    def __init__(
        self,
        skill_repo: SkillRepositoryProtocol,
        user_repo: UserRepositoryProtocol,
        session_repo: SessionRepositoryProtocol,
    ) -> None:
        self.skill_repo = skill_repo
        self.user_repo = user_repo
        self.session_repo = session_repo

    async def __call__(self, session_token: str, skill_id: UUID) -> SkillDTO:
        user_id = await self.session_repo.get_user_id_by_session_token(session_token)
        if user_id is None:
            raise SessionNotFoundError()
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

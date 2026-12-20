from todo_rpg.application.dto import SkillDTO
from todo_rpg.application.exceptions import (
    AccessDeniedError,
    UserNotFoundError,
)
from todo_rpg.application.interfaces import (
    IdProviderProtocol,
    SkillRepositoryProtocol,
    UserRepositoryProtocol,
)
from todo_rpg.application.mappers.common import SkillMapper


class GetAllSkillsInteractor:
    def __init__(
        self,
        skill_repo: SkillRepositoryProtocol,
        user_repo: UserRepositoryProtocol,
        id_provider: IdProviderProtocol,
    ) -> None:
        self.skill_repo = skill_repo
        self.user_repo = user_repo
        self.id_provider = id_provider

    async def __call__(self, limit: int, offset: int) -> list[SkillDTO]:
        user_id = await self.id_provider.get_current_user_id()
        user = await self.user_repo.get_user(user_id)
        if user is None:
            raise UserNotFoundError()
        if not user.is_admin:
            raise AccessDeniedError()
        skills = await self.skill_repo.get_all_skills(limit, offset)
        dtos = SkillMapper.to_list_dto(skills)
        return dtos

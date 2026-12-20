from todo_rpg.application.dto import SkillDTO
from todo_rpg.application.interfaces import (
    IdProviderProtocol,
    SkillRepositoryProtocol,
)
from todo_rpg.application.mappers.common import SkillMapper


class GetCurrentUserSkillsInteractor:
    def __init__(
        self, repo: SkillRepositoryProtocol, id_provider: IdProviderProtocol
    ) -> None:
        self.repo = repo
        self.id_provider = id_provider

    async def __call__(self, limit: int, offset: int) -> list[SkillDTO]:
        user_id = await self.id_provider.get_current_user_id()
        skills = await self.repo.get_skills_by_user_id(user_id, limit, offset)
        dtos = SkillMapper.to_list_dto(skills)
        return dtos

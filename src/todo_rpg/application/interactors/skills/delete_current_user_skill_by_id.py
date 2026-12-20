from uuid import UUID

from todo_rpg.application.exceptions import (
    AccessDeniedError,
    SkillNotFoundError,
)
from todo_rpg.application.interfaces import (
    IdProviderProtocol,
    SkillRepositoryProtocol,
    UoWProtocol,
)


class DeleteCurrentUserSkillInteractor:
    def __init__(
        self,
        repo: SkillRepositoryProtocol,
        uow: UoWProtocol,
        id_provider: IdProviderProtocol,
    ) -> None:
        self.repo = repo
        self.uow = uow
        self.id_provider = id_provider

    async def __call__(self, skill_id: UUID) -> None:
        user_id = await self.id_provider.get_current_user_id()
        skill = await self.repo.get_skill_by_id(skill_id)
        if skill is None:
            raise SkillNotFoundError()
        if skill.user_id != user_id:
            raise AccessDeniedError()
        skill.delete()
        await self.uow.commit()

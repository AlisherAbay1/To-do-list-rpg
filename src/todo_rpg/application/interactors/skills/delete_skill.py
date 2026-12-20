from uuid import UUID

from todo_rpg.application.exceptions import (
    AccessDeniedError,
    SkillNotFoundError,
    UserNotFoundError,
)
from todo_rpg.application.interfaces import (
    IdProviderProtocol,
    SkillRepositoryProtocol,
    UoWProtocol,
    UserRepositoryProtocol,
)


class DeleteSkillInteractor:
    def __init__(
        self,
        skill_repo: SkillRepositoryProtocol,
        user_repo: UserRepositoryProtocol,
        id_provider: IdProviderProtocol,
        uow: UoWProtocol,
    ) -> None:
        self.skill_repo = skill_repo
        self.user_repo = user_repo
        self.id_provider = id_provider
        self.uow = uow

    async def __call__(self, skill_id: UUID) -> None:
        user_id = await self.id_provider.get_current_user_id()
        user = await self.user_repo.get_user(user_id)
        if user is None:
            raise UserNotFoundError()
        if not user.is_admin:
            raise AccessDeniedError()

        skill = await self.skill_repo.get_skill_by_id(skill_id)
        if skill is None:
            raise SkillNotFoundError()
        skill.delete()
        await self.uow.commit()

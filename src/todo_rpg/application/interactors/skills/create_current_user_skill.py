from todo_rpg.application.dto import SkillDTO
from todo_rpg.application.dto.common.skills import SkillCreateDTO
from todo_rpg.application.interfaces import (
    IdProviderProtocol,
    SkillRepositoryProtocol,
    UoWProtocol,
)
from todo_rpg.application.mappers.common import SkillMapper
from todo_rpg.domain import Skill


class CreateCurrentUserSkillInteractor:
    def __init__(
        self,
        repo: SkillRepositoryProtocol,
        id_provider: IdProviderProtocol,
        uow: UoWProtocol,
    ) -> None:
        self.repo = repo
        self.id_provider = id_provider
        self.uow = uow

    async def __call__(self, dto: SkillCreateDTO) -> SkillDTO:
        user_id = await self.id_provider.get_current_user_id()
        skill = Skill(
            user_id=user_id,
            title=dto.title,
            description=dto.description,
            icon=dto.icon,
            xp=dto.xp,
        )
        skill.lvl = skill.calculate_lvl(skill.xp)
        output_dto = SkillMapper.to_dto(skill)
        self.uow.add(skill)
        await self.uow.commit()
        return output_dto

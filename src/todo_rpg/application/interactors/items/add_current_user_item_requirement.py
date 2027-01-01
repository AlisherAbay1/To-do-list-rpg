from uuid import UUID

from todo_rpg.application.dto import ItemWithRequirementsDTO
from todo_rpg.application.exceptions import (
    AccessDeniedError,
    ItemNotFoundError,
    SkillNotFoundError,
)
from todo_rpg.application.interfaces import (
    IdProviderProtocol,
    ItemRepositoryProtocol,
    SkillRepositoryProtocol,
    UoWProtocol,
)
from todo_rpg.application.mappers import ItemExtendedMapper
from todo_rpg.domain import ItemRequirement
from todo_rpg.domain.exceptions import SkillIsAlreadyInRequirementsError


class AddCurrentUserItemRequirementInteractor:
    def __init__(
        self,
        item_repo: ItemRepositoryProtocol,
        skill_repo: SkillRepositoryProtocol,
        id_provider: IdProviderProtocol,
        uow: UoWProtocol,
    ) -> None:
        self.item_repo = item_repo
        self.skill_repo = skill_repo
        self.id_provider = id_provider
        self.uow = uow

    async def __call__(
        self, item_id: UUID, skill_id: UUID, requirement_lvl: int
    ) -> ItemWithRequirementsDTO:
        user_id = await self.id_provider.get_current_user_id()

        item = await self.item_repo.get_item_by_id(item_id)
        if item is None:
            raise ItemNotFoundError()
        if item.user_id != user_id:
            raise AccessDeniedError()
        skill = await self.skill_repo.get_skill_by_id(skill_id)
        if skill is None:
            raise SkillNotFoundError()
        if skill.user_id != user_id:
            raise AccessDeniedError()
        if skill_id in [requirement.skill_id for requirement in item.requirements]:
            raise SkillIsAlreadyInRequirementsError()
        item_requirement = ItemRequirement(
            item_id=item_id, skill_id=skill_id, required_lvl=requirement_lvl
        )

        item.requirements.append(item_requirement)
        await self.uow.flush()

        item = await self.item_repo.get_item_by_id(item_id)
        if item is None:
            raise ItemNotFoundError()

        dto = ItemExtendedMapper.to_dto_with_requirements(item)

        await self.uow.commit()
        return dto

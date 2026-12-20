from todo_rpg.application.dto import UserRankCreateDTO, UserRankDTO
from todo_rpg.application.interfaces import (
    IdProviderProtocol,
    UoWProtocol,
    UserRankRepositoryProtocol,
)
from todo_rpg.application.mappers.common import UserRankMapper
from todo_rpg.domain import UserRank


class CreateCurrentUserRankInteractor:
    def __init__(
        self,
        repo: UserRankRepositoryProtocol,
        id_provider: IdProviderProtocol,
        uow: UoWProtocol,
    ) -> None:
        self.repo = repo
        self.id_provider = id_provider
        self.uow = uow

    async def __call__(self, dto: UserRankCreateDTO) -> UserRankDTO:
        user_id = await self.id_provider.get_current_user_id()
        user_rank = UserRank(user_id=user_id, title=dto.title)
        output_dto = UserRankMapper.to_dto(user_rank)
        self.uow.add(user_rank)
        await self.uow.commit()
        return output_dto

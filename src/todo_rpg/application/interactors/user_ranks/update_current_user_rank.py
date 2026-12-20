from uuid import UUID

from todo_rpg.application.dto import UserRankDTO, UserRankUpdateDTO
from todo_rpg.application.exceptions import (
    AccessDeniedError,
    UserRankNotFoundError,
)
from todo_rpg.application.interfaces import (
    IdProviderProtocol,
    UoWProtocol,
    UserRankRepositoryProtocol,
)
from todo_rpg.application.mappers import UserRankMapper
from todo_rpg.domain.sentinel_types import Unset


class UpdateCurrentUserRankInteractor:
    def __init__(
        self,
        repo: UserRankRepositoryProtocol,
        id_provider: IdProviderProtocol,
        uow: UoWProtocol,
    ) -> None:
        self.repo = repo
        self.id_provider = id_provider
        self.uow = uow

    async def __call__(self, user_rank_id: UUID, dto: UserRankUpdateDTO) -> UserRankDTO:
        user_id = await self.id_provider.get_current_user_id()
        user_rank = await self.repo.get_rank_by_id(user_rank_id)
        if user_rank is None:
            raise UserRankNotFoundError()
        if user_rank.user_id != user_id:
            raise AccessDeniedError()

        if not isinstance(dto.title, Unset) and dto.title is not None:
            user_rank.title = dto.title

        output_dto = UserRankMapper.to_dto(user_rank)

        await self.uow.commit()

        return output_dto

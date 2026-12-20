from uuid import UUID

from todo_rpg.application.dto import UserRankDTO
from todo_rpg.application.exceptions import (
    AccessDeniedError,
    UserRankNotFoundError,
)
from todo_rpg.application.interfaces import (
    IdProviderProtocol,
    UserRankRepositoryProtocol,
)
from todo_rpg.application.mappers import UserRankMapper


class GetCurrentUserRankInteractor:
    def __init__(
        self, repo: UserRankRepositoryProtocol, id_provider: IdProviderProtocol
    ) -> None:
        self.repo = repo
        self.id_provider = id_provider

    async def __call__(self, user_rank_id: UUID) -> UserRankDTO:
        user_id = await self.id_provider.get_current_user_id()
        user_rank = await self.repo.get_rank_by_id(user_rank_id)
        if user_rank is None:
            raise UserRankNotFoundError()
        if user_rank.user_id != user_id:
            raise AccessDeniedError()
        dto = UserRankMapper.to_dto(user_rank)
        return dto

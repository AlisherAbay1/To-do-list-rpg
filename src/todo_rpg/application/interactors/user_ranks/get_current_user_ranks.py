from todo_rpg.application.dto import UserRankDTO
from todo_rpg.application.interfaces import (
    IdProviderProtocol,
    UserRankRepositoryProtocol,
)
from todo_rpg.application.mappers import UserRankMapper


class GetCurrentUserRanksInteractor:
    def __init__(
        self, repo: UserRankRepositoryProtocol, id_provider: IdProviderProtocol
    ) -> None:
        self.repo = repo
        self.id_provider = id_provider

    async def __call__(self, limit: int, offset: int) -> list[UserRankDTO]:
        user_id = await self.id_provider.get_current_user_id()
        user_ranks = await self.repo.get_ranks_by_user_id(user_id, limit, offset)
        return UserRankMapper.to_list_dto(user_ranks)

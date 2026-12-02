from uuid import UUID

from todo_rpg.application.dto import UserRankDTO
from todo_rpg.application.exceptions import (
    AccessDeniedError,
    SessionNotFoundError,
    UserRankNotFoundError,
)
from todo_rpg.application.interfaces import (
    SessionRepositoryProtocol,
    UserRankRepositoryProtocol,
)
from todo_rpg.application.mappers import UserRankMapper


class GetCurrentUserRankInteractor:
    def __init__(
        self, repo: UserRankRepositoryProtocol, session_repo: SessionRepositoryProtocol
    ) -> None:
        self.repo = repo
        self.session_repo = session_repo

    async def __call__(self, user_rank_id: UUID, session_token: str) -> UserRankDTO:
        user_id = await self.session_repo.get_user_id_by_session_token(session_token)
        if user_id is None:
            raise SessionNotFoundError()
        user_rank = await self.repo.get_rank_by_id(user_rank_id)
        if user_rank is None:
            raise UserRankNotFoundError()
        if user_rank.user_id != user_id:
            raise AccessDeniedError()
        dto = UserRankMapper.to_dto(user_rank)
        return dto

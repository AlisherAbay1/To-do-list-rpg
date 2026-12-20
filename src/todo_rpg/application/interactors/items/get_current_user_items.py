from todo_rpg.application.dto import ItemDTO
from todo_rpg.application.exceptions import SessionNotFoundError
from todo_rpg.application.interfaces import (
    ItemRepositoryProtocol,
    SessionRepositoryProtocol,
)
from todo_rpg.application.mappers.common import ItemMapper


class GetCurrentUserItemsInteractor:
    def __init__(
        self, repo: ItemRepositoryProtocol, session_repo: SessionRepositoryProtocol
    ) -> None:
        self.repo = repo
        self.session_repo = session_repo

    async def __call__(
        self, session_token: str, limit: int, offset: int, include_deleted: bool
    ) -> list[ItemDTO]:
        user_id = await self.session_repo.get_user_id_by_session_token(session_token)
        if user_id is None:
            raise SessionNotFoundError()
        items = await self.repo.get_items_by_user_id(
            user_id, limit, offset, include_deleted
        )
        dtos = ItemMapper.to_list_dto(items)
        return dtos

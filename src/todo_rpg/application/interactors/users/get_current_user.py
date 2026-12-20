from todo_rpg.application.dto import UserDTO
from todo_rpg.application.exceptions import UserNotFoundError
from todo_rpg.application.interfaces import (
    IdProviderProtocol,
    UserRepositoryProtocol,
)
from todo_rpg.application.mappers.common import UserMapper


class GetCurrentUserInteractor:
    def __init__(
        self, repo: UserRepositoryProtocol, id_provider: IdProviderProtocol
    ) -> None:
        self.repo = repo
        self.id_provider = id_provider

    async def __call__(self) -> UserDTO:
        user_id = await self.id_provider.get_current_user_id()
        user = await self.repo.get_user(user_id)
        if user is None:
            raise UserNotFoundError()
        return UserMapper.to_dto(user)

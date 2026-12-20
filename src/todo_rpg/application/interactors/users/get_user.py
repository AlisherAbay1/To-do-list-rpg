from todo_rpg.application.dto import UserDTO
from todo_rpg.application.exceptions import (
    AccessDeniedError,
    TargetUserNotFoundError,
    UserNotFoundError,
)
from todo_rpg.application.interfaces import (
    IdProviderProtocol,
    UserRepositoryProtocol,
)
from todo_rpg.application.mappers.common import UserMapper


class GetUserInteractor:
    def __init__(
        self, repo: UserRepositoryProtocol, id_provider: IdProviderProtocol
    ) -> None:
        self.repo = repo
        self.id_provider = id_provider

    async def __call__(self, target_user_id: str) -> UserDTO:
        current_user_id = await self.id_provider.get_current_user_id()
        current_user = await self.repo.get_user(current_user_id)
        if current_user is None:
            raise UserNotFoundError()
        if not current_user.is_admin:
            raise AccessDeniedError()
        target_user = await self.repo.get_user(target_user_id)
        if target_user is None:
            raise TargetUserNotFoundError()
        return UserMapper.to_dto(target_user)

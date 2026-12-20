from todo_rpg.application.dto.common.users import UserPasswordDTO
from todo_rpg.application.exceptions import (
    UserNotFoundError,
)
from todo_rpg.application.interfaces import (
    IdProviderProtocol,
    PasswordManagerProtocol,
    SessionRepositoryProtocol,
    UoWProtocol,
    UserRepositoryProtocol,
)
from todo_rpg.domain.exceptions import IncorrectPasswordError


class UpdateCurrentUserPasswordInteractor:
    def __init__(
        self,
        repo: UserRepositoryProtocol,
        session_repo: SessionRepositoryProtocol,
        id_provider: IdProviderProtocol,
        password_manager: PasswordManagerProtocol,
        uow: UoWProtocol,
    ) -> None:
        self.repo = repo
        self.session_repo = session_repo
        self.id_provider = id_provider
        self.password_manager = password_manager
        self.uow = uow

    async def __call__(self, dto: UserPasswordDTO) -> None:
        user_id = await self.id_provider.get_current_user_id()

        user = await self.repo.get_user(user_id)
        if not user:
            raise UserNotFoundError()
        if not await self.password_manager.password_verify(
            dto.old_password, user.password
        ):
            raise IncorrectPasswordError()

        await self.session_repo.delete_all_user_sessions(user_id)

        user.password = await self.password_manager.hash_password(dto.new_password)
        await self.uow.commit()

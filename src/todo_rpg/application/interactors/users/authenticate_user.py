from asyncio import to_thread

from todo_rpg.application.dto.common.users import SignInDTO
from todo_rpg.application.exceptions import (
    InvalidEmailOrPasswordError,
    InvalidUsernameOrPasswordError,
)
from todo_rpg.application.interfaces import (
    PasswordManagerProtocol,
    SessionRepositoryProtocol,
    UserRepositoryProtocol,
)
from todo_rpg.infrastructure.config import SecurityConfig


class AuthenticateUserInteractor:
    def __init__(
        self,
        repo: UserRepositoryProtocol,
        session_repo: SessionRepositoryProtocol,
        password_manager: PasswordManagerProtocol,
        config: SecurityConfig,
    ) -> None:
        self.repo = repo
        self.session_repo = session_repo
        self.password_manager = password_manager
        self.hashed_password = config.hashed_password.get_secret_value()

    async def __call__(self, dto: SignInDTO) -> str:
        if "@" in dto.username_or_email:
            user = await self.repo.get_user_by_email(dto.username_or_email)
            possible_error = InvalidEmailOrPasswordError
        else:
            user = await self.repo.get_user_by_username(dto.username_or_email)
            possible_error = InvalidUsernameOrPasswordError
        if user is None:
            await to_thread(
                self.password_manager.password_verify,
                dto.password,
                self.hashed_password,
            )
            raise possible_error()
        if not await to_thread(
            self.password_manager.password_verify, dto.password, user.password
        ):
            raise possible_error()
        session_token = await self.session_repo.create_session(user.id)
        return session_token

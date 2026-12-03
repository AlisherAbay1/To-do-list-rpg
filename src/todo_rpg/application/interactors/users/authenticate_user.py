from todo_rpg.application.dto.common.users import SignInDTO
from todo_rpg.application.exceptions import (
    UncorrectEmailOrPasswordError,
    UncorrectUsernameOrPasswordError,
)
from todo_rpg.application.interfaces import (
    PasswordManagerProtocol,
    SessionRepositoryProtocol,
    UserRepositoryProtocol,
)


class AuthenticateUserInteractor:
    def __init__(
        self,
        repo: UserRepositoryProtocol,
        session_repo: SessionRepositoryProtocol,
        password_manager: PasswordManagerProtocol,
    ) -> None:
        self.repo = repo
        self.session_repo = session_repo
        self.password_manager = password_manager

    async def __call__(self, dto: SignInDTO) -> str:
        if "@" in dto.username_or_email:
            user = await self.repo.get_user_by_email(dto.username_or_email)
            possible_error = UncorrectEmailOrPasswordError
        else:
            user = await self.repo.get_user_by_username(dto.username_or_email)
            possible_error = UncorrectUsernameOrPasswordError
        if user is None:
            raise possible_error()
        if not self.password_manager.password_verify(dto.password, user.password):
            raise possible_error()
        session_token = await self.session_repo.create_session(user.id)
        return session_token

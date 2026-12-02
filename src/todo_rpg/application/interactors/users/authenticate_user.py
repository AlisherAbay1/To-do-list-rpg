from todo_rpg.application.dto.common.users import SignInDTO, UserAuthDTO
from todo_rpg.application.exceptions import UserNotFoundError
from todo_rpg.application.interfaces import (
    PasswordManagerProtocol,
    SessionRepositoryProtocol,
    UserRepositoryProtocol,
)
from todo_rpg.application.mappers.common import UserMapper
from todo_rpg.domain.exceptions import IncorrectPasswordError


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

    async def __call__(self, dto: SignInDTO) -> UserAuthDTO:
        if "@" in dto.username_or_email:
            user = await self.repo.get_user_by_email(dto.username_or_email)
        else:
            user = await self.repo.get_user_by_username(dto.username_or_email)
        if user is None:
            raise UserNotFoundError()
        if not self.password_manager.password_verify(dto.password, user.password):
            raise IncorrectPasswordError()
        session_token = await self.session_repo.create_session(user.id)
        return UserMapper.to_auth_dto(domain=user, session_token=session_token)

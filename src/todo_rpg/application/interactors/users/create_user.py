from todo_rpg.application.dto.common.users import CreateUserDTO, UserAuthDTO
from todo_rpg.application.interfaces import (
    PasswordManagerProtocol,
    SessionRepositoryProtocol,
    UoWProtocol,
    UserRepositoryProtocol,
)
from todo_rpg.domain import User
from todo_rpg.domain.exceptions import (
    EmailAlreadyTakenError,
    UsernameAlreadyTakenError,
)


class CreateUserInteractor:
    def __init__(
        self,
        repo: UserRepositoryProtocol,
        session_repo: SessionRepositoryProtocol,
        password_manager: PasswordManagerProtocol,
        uow: UoWProtocol,
    ) -> None:
        self.repo = repo
        self.session_repo = session_repo
        self.password_manager = password_manager
        self.uow = uow

    async def __call__(self, dto: CreateUserDTO) -> UserAuthDTO:
        if await self.repo.is_username_taken(dto.username):
            raise UsernameAlreadyTakenError()
        if await self.repo.is_email_taken(dto.email):
            raise EmailAlreadyTakenError()
        hashed_password = self.password_manager.hash_password(dto.password)
        user = User(
            username=dto.username,
            email=dto.email,
            password=hashed_password,
        )
        self.repo.save(user)

        user_id = user.id

        await self.uow.commit()

        session_token = await self.session_repo.create_session(user_id)

        return session_token

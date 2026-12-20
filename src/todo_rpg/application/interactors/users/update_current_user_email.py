from todo_rpg.application.dto.common.users import UserEmailDTO
from todo_rpg.application.exceptions import (
    UserNotFoundError,
)
from todo_rpg.application.interfaces import (
    IdProviderProtocol,
    PasswordManagerProtocol,
    UoWProtocol,
    UserRepositoryProtocol,
)
from todo_rpg.domain.exceptions import (
    EmailAlreadyTakenError,
    IncorrectPasswordError,
)


class UpdateCurrentUserEmailInteractor:
    def __init__(
        self,
        repo: UserRepositoryProtocol,
        id_provider: IdProviderProtocol,
        uow: UoWProtocol,
        password_manager: PasswordManagerProtocol,
    ) -> None:
        self.repo = repo
        self.id_provider = id_provider
        self.uow = uow
        self.password_manager = password_manager

    async def __call__(self, dto: UserEmailDTO) -> None:
        user_id = await self.id_provider.get_current_user_id()
        user = await self.repo.get_user(user_id)
        if not user:
            raise UserNotFoundError()
        if not await self.password_manager.password_verify(dto.password, user.password):
            raise IncorrectPasswordError()
        if await self.repo.get_user_by_email(dto.new_email):
            raise EmailAlreadyTakenError()
        user.email = dto.new_email
        await self.repo.save(user)
        await self.uow.commit()

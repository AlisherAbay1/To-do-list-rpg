from dishka import Provider, Scope, provide

from todo_rpg.application.interactors import (
    AuthenticateUserInteractor,
    ChangeCurrentUserRankInteractor,
    CreateUserInteractor,
    DeleteCurrentUserInteractor,
    DeleteSessionInteractor,
    GetAllUsersInteractor,
    GetCurrentUserInteractor,
    GetSessionTimeInteractor,
    GetUserInteractor,
    RefreshSessionTokenInteractor,
    UpdateCurrentUserEmailInteractor,
    UpdateCurrentUserPasswordInteractor,
)
from todo_rpg.application.interfaces import (
    UserRepositoryProtocol,
)
from todo_rpg.infrastructure.database.repositories import UserRepository


class UserProvider(Provider):
    scope = Scope.REQUEST
    user_repository = provide(UserRepository, provides=UserRepositoryProtocol)
    get_users_interactor = provide(GetAllUsersInteractor)
    update_current_user_email_interactor = provide(UpdateCurrentUserEmailInteractor)
    delete_current_user_interactor = provide(DeleteCurrentUserInteractor)
    get_user_interactor = provide(GetUserInteractor)
    get_session_time_interactor = provide(GetSessionTimeInteractor)
    update_current_user_password_interactor = provide(
        UpdateCurrentUserPasswordInteractor
    )
    create_user_interactor = provide(CreateUserInteractor)
    get_current_user = provide(GetCurrentUserInteractor)
    authenticate_user_interactor = provide(AuthenticateUserInteractor)
    delete_session_interactor = provide(DeleteSessionInteractor)
    refresh_session_token_interactor = provide(RefreshSessionTokenInteractor)
    change_current_user_rank = provide(ChangeCurrentUserRankInteractor)

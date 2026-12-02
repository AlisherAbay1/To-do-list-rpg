from dishka import Provider, Scope, provide

from todo_rpg.application.interactors import (
    ClearExpiredTasksInteractor,
    CompleteTaskInteractor,
    CreateCurrentUserTaskInteractor,
    DeleteCurrentUserTaskInteractor,
    GetAllTasksInteractor,
    GetCurrentUserDailyTasksInteractor,
    GetCurrentUserDeletedTasksInteractor,
    GetCurrentUserTaskInteractor,
    GetCurrentUserTasksInteractor,
    GetOverdueTasksInteractor,
    GetTodaysDeadlineInteractor,
    UncompleteTaskInteractor,
    UpdateCurrentUserTaskInteractor,
)
from todo_rpg.application.interfaces import (
    TaskHistoryRepositoryProtocol,
    TaskRepositoryProtocol,
)
from todo_rpg.infrastructure.database.repositories import (
    TaskHistoryRepository,
    TaskRepository,
)


class TaskProvider(Provider):
    scope = Scope.REQUEST
    task_repository = provide(TaskRepository, provides=TaskRepositoryProtocol)
    task_history_repository = provide(
        TaskHistoryRepository, provides=TaskHistoryRepositoryProtocol
    )
    get_all_tasks = provide(GetAllTasksInteractor)
    get_current_user_tasks = provide(GetCurrentUserTasksInteractor)
    get_task = provide(GetCurrentUserTaskInteractor)
    create_task = provide(CreateCurrentUserTaskInteractor)
    update_task = provide(UpdateCurrentUserTaskInteractor)
    delete_task = provide(DeleteCurrentUserTaskInteractor)
    complete_task = provide(CompleteTaskInteractor)
    uncomplete_task = provide(UncompleteTaskInteractor)
    get_deleted_tasks = provide(GetCurrentUserDeletedTasksInteractor)
    get_daily_tasks = provide(GetCurrentUserDailyTasksInteractor)
    get_overdue_tasks = provide(GetOverdueTasksInteractor)
    get_todays_deadline_tasks = provide(GetTodaysDeadlineInteractor)
    clear_expired_tasks = provide(ClearExpiredTasksInteractor)

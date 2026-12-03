from todo_rpg.domain.exceptions import ToDoRpgBaseError


class UserNotFoundError(ToDoRpgBaseError):
    pass


class UncorrectUsernameOrPasswordError(ToDoRpgBaseError):
    pass


class UncorrectEmailOrPasswordError(ToDoRpgBaseError):
    pass


class TargetUserNotFoundError(ToDoRpgBaseError):
    pass


class TaskNotFoundError(ToDoRpgBaseError):
    pass


class TaskNotFoundInHistoryError(ToDoRpgBaseError):
    pass


class TaskHistoryNotFoundError(ToDoRpgBaseError):
    pass


class SkillNotFoundError(ToDoRpgBaseError):
    pass


class ItemNotFoundError(ToDoRpgBaseError):
    pass


class SessionNotFoundError(ToDoRpgBaseError):
    pass


class UnableToDeleteUserSessionsError(ToDoRpgBaseError):
    pass


class AccessDeniedError(ToDoRpgBaseError):
    pass


class TaskCategoryNotFoundError(ToDoRpgBaseError):
    pass


class ShopListingNotFoundError(ToDoRpgBaseError):
    pass


class ShopTransactionNotFoundError(ToDoRpgBaseError):
    pass


class InventoryItemNotFoundError(ToDoRpgBaseError):
    pass


class ShopTransactionCannotBeCancelledError(ToDoRpgBaseError):
    pass


class ShopListingAlreadyExistsError(ToDoRpgBaseError):
    pass


class UserRankNotFoundError(ToDoRpgBaseError):
    pass

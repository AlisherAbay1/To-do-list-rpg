from todo_rpg.domain.value_objects import UnmetRequirement


class ToDoRpgBaseException(Exception):
    pass


class TaskAlreadyDoneError(ToDoRpgBaseException):
    pass


class TaskExecutedTooEarlyError(ToDoRpgBaseException):
    pass


class EmailAlreadyTakenError(ToDoRpgBaseException):
    pass


class IncorrectPasswordError(ToDoRpgBaseException):
    pass


class UsernameAlreadyTakenError(ToDoRpgBaseException):
    pass


class ShopListingAmountIsZeroError(ToDoRpgBaseException):
    pass


class UserBalanceNotEnoughError(ToDoRpgBaseException):
    pass


class UserDoesntFitSkillRequirementsError(ToDoRpgBaseException):
    def __init__(self, requirements: list[UnmetRequirement]) -> None:
        super().__init__(f"Invalid requirements: {requirements}")
        self.requirements = requirements


class SkillIsAlreadyInRequirementsError(ToDoRpgBaseException):
    pass

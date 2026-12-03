from todo_rpg.domain.value_objects import UnmetRequirement


class ToDoRpgBaseError(Exception):
    pass


class TaskAlreadyDoneError(ToDoRpgBaseError):
    pass


class TaskExecutedTooEarlyError(ToDoRpgBaseError):
    pass


class EmailAlreadyTakenError(ToDoRpgBaseError):
    pass


class IncorrectPasswordError(ToDoRpgBaseError):
    pass


class UsernameAlreadyTakenError(ToDoRpgBaseError):
    pass


class ShopListingAmountIsZeroError(ToDoRpgBaseError):
    pass


class UserBalanceNotEnoughError(ToDoRpgBaseError):
    pass


class SkillRequirementsNotMetError(ToDoRpgBaseError):
    def __init__(self, requirements: list[UnmetRequirement]) -> None:
        super().__init__(f"Invalid requirements: {requirements}")
        self.requirements = requirements


class SkillIsAlreadyInRequirementsError(ToDoRpgBaseError):
    pass

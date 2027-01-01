from typing import TypedDict

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from todo_rpg.application.exceptions import (
    AccessDeniedError,
    InvalidEmailOrPasswordError,
    InvalidUsernameOrPasswordError,
    InventoryItemNotFoundError,
    ItemNotFoundError,
    SessionNotFoundError,
    ShopListingAlreadyExistsError,
    ShopListingNotFoundError,
    ShopTransactionCannotBeCancelledError,
    ShopTransactionNotFoundError,
    SkillNotFoundError,
    TargetUserNotFoundError,
    TaskCategoryNotFoundError,
    TaskHistoryNotFoundError,
    TaskNotFoundError,
    UnableToDeleteUserSessionsError,
    UserNotFoundError,
    UserRankNotFoundError,
)
from todo_rpg.domain.exceptions import (
    EmailAlreadyTakenError,
    IncorrectPasswordError,
    ShopListingAmountIsZeroError,
    SkillIsAlreadyInRequirementsError,
    SkillRequirementsNotMetError,
    TaskAlreadyDoneError,
    TaskExecutedTooEarlyError,
    UserBalanceNotEnoughError,
    UsernameAlreadyTakenError,
)


class ErrorResponse(TypedDict):
    status: int
    detail: str


ERRORS: dict[type[Exception], ErrorResponse] = {
    InvalidEmailOrPasswordError: {"status": 401, "detail": "Invalid email or password"},
    InvalidUsernameOrPasswordError: {
        "status": 401,
        "detail": "Invalid username or password",
    },
    IncorrectPasswordError: {"status": 401, "detail": "Incorrect password"},
    SessionNotFoundError: {"status": 401, "detail": "Session not found"},
    UserBalanceNotEnoughError: {"status": 402, "detail": "Not enough balance"},
    AccessDeniedError: {"status": 403, "detail": "Access denied"},
    UserNotFoundError: {"status": 404, "detail": "User not found"},
    TargetUserNotFoundError: {"status": 404, "detail": "Target user not found"},
    TaskNotFoundError: {"status": 404, "detail": "Task not found"},
    SkillNotFoundError: {"status": 404, "detail": "Skill not found"},
    ItemNotFoundError: {"status": 404, "detail": "Item not found"},
    TaskCategoryNotFoundError: {"status": 404, "detail": "Task category not found"},
    ShopListingNotFoundError: {"status": 404, "detail": "Shop listing not found"},
    ShopTransactionNotFoundError: {
        "status": 404,
        "detail": "Shop transaction not found",
    },
    InventoryItemNotFoundError: {"status": 404, "detail": "Inventory item not found"},
    TaskHistoryNotFoundError: {"status": 404, "detail": "Task history not found"},
    UserRankNotFoundError: {"status": 404, "detail": "User rank not found"},
    SkillIsAlreadyInRequirementsError: {
        "status": 409,
        "detail": "Skill is already in requirements",
    },
    ShopListingAmountIsZeroError: {
        "status": 409,
        "detail": "Shop listing amount is zero",
    },
    EmailAlreadyTakenError: {"status": 409, "detail": "Email already taken"},
    TaskAlreadyDoneError: {"status": 409, "detail": "Task repeat limit is 0"},
    UsernameAlreadyTakenError: {"status": 409, "detail": "Username already taken"},
    ShopTransactionCannotBeCancelledError: {
        "status": 409,
        "detail": "Shop transaction cannot be cancelled",
    },
    ShopListingAlreadyExistsError: {
        "status": 409,
        "detail": "Shop listing already exists",
    },
    TaskExecutedTooEarlyError: {"status": 429, "detail": "Task executed too early"},
    UnableToDeleteUserSessionsError: {
        "status": 503,
        "detail": "The operation failed, please try again",
    },
}


async def handle_basic_exception(request: Request, exc: Exception) -> JSONResponse:
    error = ERRORS[type(exc)]
    return JSONResponse(
        status_code=error["status"], content={"detail": error["detail"]}
    )


def register_exceptions(app: FastAPI):
    for error in ERRORS:
        app.add_exception_handler(error, handle_basic_exception)

    @app.exception_handler(SkillRequirementsNotMetError)
    async def skill_requirements_not_met(
        request: Request, exc: SkillRequirementsNotMetError
    ):
        return JSONResponse(
            status_code=403,
            content={
                "detail": "User doesn't meet skill requirements",
                "requirements": [
                    {
                        "skill_title": requirement.skill_title,
                        "required_lvl": requirement.required_lvl,
                        "current_lvl": requirement.current_lvl,
                    }
                    for requirement in exc.requirements
                ],
            },
        )

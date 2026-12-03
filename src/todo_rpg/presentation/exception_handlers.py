from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from todo_rpg.application.exceptions import (
    AccessDeniedError,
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
    TaskNotFoundInHistoryError,
    UnableToDeleteUserSessionsError,
    UncorrectEmailOrPasswordError,
    UncorrectUsernameOrPasswordError,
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


def register_exceptions(app: FastAPI):
    @app.exception_handler(UncorrectEmailOrPasswordError)
    async def uncorrect_email_or_password(
        request: Request, exc: UncorrectEmailOrPasswordError
    ):
        return JSONResponse(
            status_code=401, content={"detail": "Uncorrect email or password"}
        )

    @app.exception_handler(UncorrectUsernameOrPasswordError)
    async def uncorrect_username_or_password(
        request: Request, exc: UncorrectUsernameOrPasswordError
    ):
        return JSONResponse(
            status_code=401, content={"detail": "Uncorrect username or password"}
        )

    @app.exception_handler(SkillIsAlreadyInRequirementsError)
    async def skill_is_already_in_requirements(
        request: Request, exc: SkillIsAlreadyInRequirementsError
    ):
        return JSONResponse(
            status_code=409, content={"detail": "Skill is already in requirements"}
        )

    @app.exception_handler(ShopListingAmountIsZeroError)
    async def shop_listing_amount_is_zero(
        request: Request, exc: ShopListingAmountIsZeroError
    ):
        return JSONResponse(
            status_code=409, content={"detail": "Shop listing amount is zero"}
        )

    @app.exception_handler(UserNotFoundError)
    async def user_not_found(request: Request, exc: UserNotFoundError):
        return JSONResponse(status_code=404, content={"detail": "User not found"})

    @app.exception_handler(TargetUserNotFoundError)
    async def target_user_not_found(request: Request, exc: TargetUserNotFoundError):
        return JSONResponse(
            status_code=404, content={"detail": "Target user not found"}
        )

    @app.exception_handler(EmailAlreadyTakenError)
    async def email_already_taken(request: Request, exc: EmailAlreadyTakenError):
        return JSONResponse(status_code=409, content={"detail": "Email already taken"})

    @app.exception_handler(IncorrectPasswordError)
    async def incorrect_password(request: Request, exc: IncorrectPasswordError):
        return JSONResponse(status_code=401, content={"detail": "Incorrect password"})

    @app.exception_handler(TaskNotFoundError)
    async def task_not_found(request: Request, exc: TaskNotFoundError):
        return JSONResponse(status_code=404, content={"detail": "Task not found"})

    @app.exception_handler(TaskExecutedTooEarlyError)
    async def task_executed_too_early(request: Request, exc: TaskNotFoundError):
        return JSONResponse(
            status_code=429, content={"detail": "Task executed too early"}
        )

    @app.exception_handler(TaskAlreadyDoneError)
    async def task_already_done(request: Request, exc: TaskAlreadyDoneError):
        return JSONResponse(
            status_code=409, content={"detail": "Task repeat limit is 0"}
        )

    @app.exception_handler(SkillNotFoundError)
    async def skill_not_found(request: Request, exc: SkillNotFoundError):
        return JSONResponse(status_code=404, content={"detail": "Skill not found"})

    @app.exception_handler(TaskNotFoundInHistoryError)
    async def task_not_found_in_history(
        request: Request, exc: TaskNotFoundInHistoryError
    ):
        return JSONResponse(
            status_code=404, content={"detail": "Task not found in task history"}
        )

    @app.exception_handler(ItemNotFoundError)
    async def item_not_found(request: Request, exc: ItemNotFoundError):
        return JSONResponse(status_code=404, content={"detail": "Item not found"})

    @app.exception_handler(UsernameAlreadyTakenError)
    async def username_already_exists(request: Request, exc: UsernameAlreadyTakenError):
        return JSONResponse(
            status_code=409, content={"detail": "Username already taken"}
        )

    @app.exception_handler(SessionNotFoundError)
    async def session_not_found(request: Request, exc: SessionNotFoundError):
        return JSONResponse(status_code=401, content={"detail": "Session not found"})

    @app.exception_handler(UnableToDeleteUserSessionsError)
    async def unable_to_delete_user_sessions(
        request: Request, exc: UnableToDeleteUserSessionsError
    ):
        return JSONResponse(
            status_code=503,
            content={"detail": "The operation failed, please try again"},
        )

    @app.exception_handler(AccessDeniedError)
    async def task_access_denied(request: Request, exc: AccessDeniedError):
        return JSONResponse(status_code=403, content={"detail": "Access denied"})

    @app.exception_handler(TaskCategoryNotFoundError)
    async def task_category_not_found(request: Request, exc: TaskCategoryNotFoundError):
        return JSONResponse(
            status_code=404, content={"detail": "Task category not found"}
        )

    @app.exception_handler(ShopListingNotFoundError)
    async def shop_listing_not_found(request: Request, exc: ShopListingNotFoundError):
        return JSONResponse(
            status_code=404, content={"detail": "Shop listing not found"}
        )

    @app.exception_handler(ShopTransactionNotFoundError)
    async def shop_transaction_not_found(
        request: Request, exc: ShopTransactionNotFoundError
    ):
        return JSONResponse(
            status_code=404, content={"detail": "Shop transaction not found"}
        )

    @app.exception_handler(InventoryItemNotFoundError)
    async def inventory_item_not_found(
        request: Request, exc: InventoryItemNotFoundError
    ):
        return JSONResponse(
            status_code=404, content={"detail": "Inventory item not found"}
        )

    @app.exception_handler(ShopTransactionCannotBeCancelledError)
    async def shop_transaction_cannot_be_cancelled(
        request: Request, exc: ShopTransactionCannotBeCancelledError
    ):
        return JSONResponse(
            status_code=409, content={"detail": "Shop transaction cannot be cancelled."}
        )

    @app.exception_handler(TaskHistoryNotFoundError)
    async def task_history_not_found(request: Request, exc: TaskHistoryNotFoundError):
        return JSONResponse(
            status_code=404, content={"detail": "Task history not found"}
        )

    @app.exception_handler(UserRankNotFoundError)
    async def user_rank_not_found(request: Request, exc: UserRankNotFoundError):
        return JSONResponse(status_code=404, content={"detail": "User rank not found"})

    @app.exception_handler(UserBalanceNotEnoughError)
    async def user_balance_not_enough(request: Request, exc: UserBalanceNotEnoughError):
        return JSONResponse(status_code=402, content={"detail": "Balance not enough"})

    @app.exception_handler(SkillRequirementsNotMetError)
    async def user_doesnt_fit_requirements(
        request: Request, exc: SkillRequirementsNotMetError
    ):
        return JSONResponse(
            status_code=403,
            content={
                "detail": "User doesnt fit skill requirements",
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

    @app.exception_handler(ShopListingAlreadyExistsError)
    async def shop_listing_already_exists(
        request: Request, exc: ShopListingAlreadyExistsError
    ):
        return JSONResponse(
            status_code=409, content={"detail": "Shop listing already exists"}
        )

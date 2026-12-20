from contextlib import asynccontextmanager

from dishka.integrations.fastapi import setup_dishka
from fastapi import FastAPI

from todo_rpg.infrastructure.config import load_config
from todo_rpg.infrastructure.di import get_dishka_container
from todo_rpg.presentation.api.exception_handlers import register_exceptions
from todo_rpg.presentation.api.routers import (
    inventory_router,
    items_router,
    shop_router,
    shop_transactions_router,
    skills_router,
    stats_router,
    task_categories_router,
    tasks_router,
    user_ranks_router,
    users_router,
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    load_config()
    yield
    await app.state.dishka_container.close()


def setup_fastapi_routers(app: FastAPI):
    app.include_router(router=users_router, tags=["users"])
    app.include_router(router=tasks_router, tags=["tasks"])
    app.include_router(router=skills_router, tags=["skills"])
    app.include_router(router=items_router, tags=["items"])
    app.include_router(router=inventory_router, tags=["inventory"])
    app.include_router(router=shop_router, tags=["shop"])
    app.include_router(router=task_categories_router, tags=["task_categories"])
    app.include_router(router=stats_router, tags=["stats"])
    app.include_router(router=user_ranks_router, tags=["user_ranks"])
    app.include_router(router=shop_transactions_router, tags=["shop_transactions"])


app = FastAPI(lifespan=lifespan)

setup_fastapi_routers(app)
register_exceptions(app)

container = get_dishka_container()
setup_dishka(container, app)

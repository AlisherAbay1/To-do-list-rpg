from .inventory import router as inventory_router
from .items import router as items_router
from .shop import router as shop_router
from .shop_transaction import router as shop_transactions_router
from .skills import router as skills_router
from .stats import router as stats_router
from .task_categories import router as task_categories_router
from .tasks import router as tasks_router
from .user_ranks import router as user_ranks_router
from .users import router as users_router

__all__ = (
    "inventory_router",
    "items_router",
    "shop_router",
    "shop_transactions_router",
    "skills_router",
    "stats_router",
    "task_categories_router",
    "tasks_router",
    "user_ranks_router",
    "users_router",
)

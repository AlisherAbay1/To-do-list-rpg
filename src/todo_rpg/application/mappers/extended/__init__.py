from .inventory import ExtendedInventoryMapper
from .items import ItemExtendedMapper
from .shop import ExtendedShopMapper
from .skills import ExtendedSkillMapper
from .stats import StatsMapper
from .task_categories import ExtendedTaskCategoriesMapper
from .tasks import ExtendedTaskMapper

__all__ = (
    "ExtendedInventoryMapper",
    "ExtendedShopMapper",
    "ExtendedSkillMapper",
    "ExtendedTaskCategoriesMapper",
    "ExtendedTaskMapper",
    "ItemExtendedMapper",
    "StatsMapper",
)

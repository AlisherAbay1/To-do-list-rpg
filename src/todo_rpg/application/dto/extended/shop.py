from dataclasses import dataclass
from uuid import UUID

from todo_rpg.application.dto.common import (
    InventoryShortDTO,
    ShopListingShortDTO,
    SkillRequirementsWithFitRequirementDTO,
)


@dataclass(slots=True)
class ShopListingShortWithFitRequirementsDTO:
    id: UUID
    item_id: UUID
    price: int
    quantity: int
    fit_requirements: bool
    skill_requirements: list[SkillRequirementsWithFitRequirementDTO]


@dataclass(slots=True)
class ShopListingShortWithShortInventoryItemDTO:
    shop_listing: ShopListingShortDTO
    inventory_item: InventoryShortDTO
    balance: int

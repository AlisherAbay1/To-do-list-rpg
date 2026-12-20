from uuid import UUID

from pydantic import BaseModel

from todo_rpg.presentation.api.schemas.common import (
    InventoryShortSchemaRead,
    ShopListingShortSchemaRead,
    SkillRequirementsWithFitRequirementSchema,
)


class ShopListingShortWithFitRequirementsSchema(BaseModel):
    id: UUID
    item_id: UUID
    price: int
    quantity: int
    fit_requirements: bool
    skill_requirements: list[SkillRequirementsWithFitRequirementSchema]


class ShopListingShortWithShortInventoryItemSchema(BaseModel):
    shop_listing: ShopListingShortSchemaRead
    inventory_item: InventoryShortSchemaRead
    balance: int

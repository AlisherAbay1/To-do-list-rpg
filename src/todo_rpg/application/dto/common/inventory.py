from dataclasses import dataclass
from uuid import UUID


@dataclass(slots=True)
class InventoryDTO:
    id: UUID
    user_id: UUID
    item_id: UUID
    quantity: int


@dataclass(slots=True)
class InventoryShortDTO:
    id: UUID
    item_id: UUID
    quantity: int

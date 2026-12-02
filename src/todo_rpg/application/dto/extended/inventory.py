from dataclasses import dataclass
from uuid import UUID

from todo_rpg.application.dto import ItemDTO


@dataclass(slots=True)
class InventoryShortWithItemDTO:
    id: UUID
    item_id: UUID
    quantity: int

    item: ItemDTO

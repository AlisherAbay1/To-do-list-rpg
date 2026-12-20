from uuid import UUID

from pydantic import BaseModel


class InventoryShortSchemaRead(BaseModel):
    id: UUID
    item_id: UUID
    quantity: int

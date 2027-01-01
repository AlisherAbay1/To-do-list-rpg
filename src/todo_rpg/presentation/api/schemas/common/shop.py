from typing import Annotated
from uuid import UUID

from pydantic import BaseModel, Field

MAX_PRICE = 1_000_000_000_000
MAX_QUANTITY = 1_000_000_000


class ShopListingShortSchemaRead(BaseModel):
    id: UUID
    item_id: UUID
    price: int
    quantity: int


class ShopListingSchemaCreate(BaseModel):
    item_id: UUID
    price: int = Field(default=0, ge=0, le=MAX_PRICE)
    quantity: int = Field(default=1, ge=1, le=MAX_QUANTITY)


class ShopListingSchemaUpdate(BaseModel):
    price: Annotated[int, Field(ge=0, le=MAX_PRICE)] | None = None
    quantity: Annotated[int, Field(ge=1)] | None = None

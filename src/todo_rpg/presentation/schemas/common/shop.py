from typing import Annotated
from uuid import UUID

from pydantic import BaseModel, Field


class ShopListingSchemaRead(BaseModel):
    id: UUID
    user_id: UUID
    item_id: UUID
    price: int
    quantity: int


class ShopListingShortSchemaRead(BaseModel):
    id: UUID
    item_id: UUID
    price: int
    quantity: int


class ShopListingSchemaCreate(BaseModel):
    item_id: UUID
    price: int = Field(default=0, ge=0)
    quantity: int = Field(default=1, ge=1)


class ShopListingSchemaUpdate(BaseModel):
    price: Annotated[int, Field(ge=0)] | None = None
    quantity: Annotated[int, Field(ge=1)] | None = None

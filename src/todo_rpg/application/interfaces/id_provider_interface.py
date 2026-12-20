from typing import Protocol
from uuid import UUID


class IdProviderProtocol(Protocol):
    async def get_current_user_id(self) -> UUID: ...

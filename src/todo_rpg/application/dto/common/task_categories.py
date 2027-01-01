from dataclasses import dataclass
from uuid import UUID

from todo_rpg.domain.sentinel_types import Unset


@dataclass
class TaskCategoryDTO:
    id: UUID
    user_id: UUID
    title: str
    color: str


@dataclass
class TaskCategoryCreateDTO:
    title: str
    color: str


@dataclass
class TaskCategoryUpdateDTO:
    title: str | Unset
    color: str | Unset

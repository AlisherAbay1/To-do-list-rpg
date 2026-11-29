from datetime import datetime, timezone
from typing import Optional
from uuid import UUID

from sqlalchemy import DateTime, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from uuid6 import uuid7

from todo_rpg.domain.item_requirements import ItemRequirement
from todo_rpg.infrastructure.database.models.base import Base
from todo_rpg.domain.value_objects import UnmetRequirement


class Item(Base, kw_only=True):
    __tablename__ = "item"

    id: Mapped[UUID] = mapped_column(primary_key=True, default_factory=uuid7)
    user_id: Mapped[UUID] = mapped_column(ForeignKey("user.id", ondelete="CASCADE"))
    title: Mapped[str] = mapped_column(String(255))
    description: Mapped[Optional[str]] = mapped_column(default=None)
    deleted: Mapped[bool] = mapped_column(default=False)
    deleted_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=True), default=None
    )

    requirements: Mapped[list["ItemRequirement"]] = relationship(
        lazy="selectin", init=False, default_factory=list
    )

    def delete(self) -> None:
        self.deleted = True
        self.deleted_at = datetime.now(tz=timezone.utc)

    def are_requirements_met(self) -> bool:
        return all(
            [requirement.is_requirement_met() for requirement in self.requirements]
        )

    def get_unmet_requirements(self) -> list:
        unmet_requirements = []
        for requirement in self.requirements:
            if not requirement.is_requirement_met():
                unmet_requirements.append(
                    UnmetRequirement(
                        skill_title=requirement.skill.title,
                        required_lvl=requirement.required_lvl,
                        current_lvl=requirement.skill.lvl,
                    )
                )
        return unmet_requirements

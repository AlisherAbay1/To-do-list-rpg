from uuid import UUID

from sqlalchemy import BigInteger, ForeignKey, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column
from uuid6 import uuid7

from todo_rpg.infrastructure.database.models.base import Base


class User(Base, kw_only=True):
    __tablename__ = "user"
    __table_args__ = (
        UniqueConstraint("username", name="user_username_key"),
        UniqueConstraint("email", name="user_email_key"),
    )

    id: Mapped[UUID] = mapped_column(primary_key=True, default_factory=uuid7)
    username: Mapped[str] = mapped_column(String(25))
    email: Mapped[str]
    password: Mapped[str]
    lvl: Mapped[int] = mapped_column(BigInteger, default=1)
    xp: Mapped[int] = mapped_column(BigInteger, default=0)
    is_admin: Mapped[bool] = mapped_column(default=False)
    current_rank_id: Mapped[UUID | None] = mapped_column(
        ForeignKey("rank.id", use_alter=True, ondelete="SET NULL"), default=None
    )
    profile_picture: Mapped[str | None] = mapped_column(default=None)
    gold: Mapped[int] = mapped_column(BigInteger, default=0)
    language: Mapped[str] = mapped_column(String(255), default="eng")
    timezone: Mapped[str] = mapped_column(String(255), default="UTC")

    def apply_rewards(self, xp_earned: int, gold_earned: int):
        self.xp += xp_earned
        self.lvl = self.calculate_lvl(self.xp)
        self.gold += gold_earned

    def cancel_rewards(self, xp_earned: int, gold_earned: int):
        self.xp = max(0, self.xp - xp_earned)
        self.lvl = self.calculate_lvl(self.xp)
        self.gold = max(0, self.gold - gold_earned)

    def calculate_lvl(self, xp: int):
        return 1 + xp // 1000

    def calculate_xp_for_next_lvl(self, xp: int) -> int:
        return 1000 - xp % 1000

from uuid import UUID

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from todo_rpg.infrastructure.database.models.base import Base


class TasksToSkills(Base):
    __tablename__ = "tasks_to_skills"

    task_id: Mapped[UUID] = mapped_column(
        ForeignKey("task.id", ondelete="CASCADE"), primary_key=True
    )
    skill_id: Mapped[UUID] = mapped_column(
        ForeignKey("skill.id", ondelete="CASCADE"), primary_key=True
    )


class TasksToItems(Base):
    __tablename__ = "tasks_to_items"

    task_id: Mapped[UUID] = mapped_column(
        ForeignKey("task.id", ondelete="CASCADE"), primary_key=True
    )
    item_id: Mapped[UUID] = mapped_column(
        ForeignKey("item.id", ondelete="CASCADE"), primary_key=True
    )


class TasksHistoryToItems(Base):
    __tablename__ = "tasks_history_to_items"

    task_history_id: Mapped[UUID] = mapped_column(
        ForeignKey("task_history.id", ondelete="CASCADE"), primary_key=True
    )
    item_id: Mapped[UUID] = mapped_column(
        ForeignKey("item.id", ondelete="CASCADE"), primary_key=True
    )


class TasksHistoryToSkills(Base):
    __tablename__ = "tasks_history_to_skills"

    task_history_id: Mapped[UUID] = mapped_column(
        ForeignKey("task_history.id", ondelete="CASCADE"), primary_key=True
    )
    skill_id: Mapped[UUID] = mapped_column(
        ForeignKey("skill.id", ondelete="CASCADE"), primary_key=True
    )

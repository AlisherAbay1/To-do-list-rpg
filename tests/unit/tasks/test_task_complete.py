from datetime import UTC, datetime

import pytest

from tests.factories import make_task
from todo_rpg.domain.enums import TaskRepeatFrequency
from todo_rpg.domain.exceptions import (
    TaskAlreadyDoneError,
    TaskExecutedTooEarlyError,
)


def test_repeat_limit():
    task = make_task(repeat_limit=7)
    task.complete()
    assert task.repeat_limit == 6


def test_task_already_done_error():
    task = make_task(repeat_limit=0)
    with pytest.raises(TaskAlreadyDoneError):
        task.complete()


@pytest.mark.parametrize(
    "repeat_frequency",
    [
        TaskRepeatFrequency.DAILY,
        TaskRepeatFrequency.ONCE_TWO_DAYS,
        TaskRepeatFrequency.WEEKLY,
    ],
)
def test_task_executed_too_early_error(repeat_frequency: TaskRepeatFrequency):
    task = make_task(
        last_completed_at=datetime.now(tz=UTC),
        repeat_frequency=repeat_frequency,
    )
    with pytest.raises(TaskExecutedTooEarlyError):
        task.complete()


def test_if_time_updated():
    task = make_task()
    previous_time = task.last_completed_at
    task.complete()
    assert previous_time != task.last_completed_at

from dishka.integrations.taskiq import setup_dishka
from taskiq import TaskiqEvents

import todo_rpg.infrastructure.broker_tasks  # noqa: F401
from todo_rpg.infrastructure.broker import broker
from todo_rpg.infrastructure.di import get_dishka_container

container = get_dishka_container()

setup_dishka(broker=broker, container=container)


@broker.on_event(TaskiqEvents.WORKER_SHUTDOWN)
async def shutdown():
    await container.close()

from taskiq import TaskiqScheduler
from taskiq.middlewares import SmartRetryMiddleware
from taskiq.schedule_sources import LabelScheduleSource
from taskiq_redis import RedisStreamBroker

from todo_rpg.infrastructure.config import load_redis_config

redis_config = load_redis_config()

broker = RedisStreamBroker(
    url=f"redis://{redis_config.host}:{redis_config.port}"
).with_middlewares(SmartRetryMiddleware())

scheduler = TaskiqScheduler(broker=broker, sources=[LabelScheduleSource(broker)])

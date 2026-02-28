from src.app.core.queue import redis_settings
from src.app.workers.tasks import heartbeat, shutdown, startup


class WorkerSettings:
    functions = [heartbeat]
    on_startup = startup
    on_shutdown = shutdown
    redis_settings = redis_settings()

from collections.abc import AsyncGenerator

from dishka import Provider, Scope, provide
from redis.asyncio import ConnectionPool, Redis
from sqlalchemy.engine import URL
from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

from todo_rpg.application.interfaces import (
    IdProviderProtocol,
    PasswordManagerProtocol,
    SessionRepositoryProtocol,
    UoWProtocol,
)
from todo_rpg.infrastructure.config import (
    DatabaseConfig,
    RedisConfig,
    SecurityConfig,
    SessionConfig,
    load_database_config,
    load_redis_config,
    load_security_config,
    load_session_config,
)
from todo_rpg.infrastructure.database.repositories import (
    RedisSessionRepository,
    UoW,
)
from todo_rpg.infrastructure.security import PasswordManager
from todo_rpg.presentation.api.cookie_id_provider import CookieIdProvider


class AppProvider(Provider):
    @provide(scope=Scope.APP)
    def get_db_url(self, config: DatabaseConfig) -> URL:
        return config.db_url

    @provide(scope=Scope.APP)
    async def get_async_engine(self, url: URL) -> AsyncGenerator[AsyncEngine, None]:
        engine = create_async_engine(url)
        yield engine
        await engine.dispose()

    @provide(scope=Scope.APP)
    def get_session_maker(
        self, engine: AsyncEngine
    ) -> async_sessionmaker[AsyncSession]:
        return async_sessionmaker(bind=engine)

    @provide(scope=Scope.REQUEST)
    async def get_pgsql_session(
        self, session_maker: async_sessionmaker[AsyncSession]
    ) -> AsyncGenerator[AsyncSession]:
        async with session_maker() as session:
            yield session

    @provide(scope=Scope.APP)
    def get_redis_connection_pool(self, config: RedisConfig) -> ConnectionPool:
        pool = ConnectionPool(
            host=config.host,
            port=config.port,
            encoding=config.encoding,
            decode_responses=True,
        )
        return pool

    @provide(scope=Scope.APP)
    async def get_redis_session(self, pool: ConnectionPool) -> AsyncGenerator[Redis]:
        redis = Redis.from_pool(pool)
        yield redis
        await redis.aclose()

    @provide(scope=Scope.APP)
    async def get_database_config(self) -> DatabaseConfig:
        return load_database_config()

    @provide(scope=Scope.APP)
    async def get_redis_config(self) -> RedisConfig:
        return load_redis_config()

    @provide(scope=Scope.APP)
    async def get_session_config(self) -> SessionConfig:
        return load_session_config()

    @provide(scope=Scope.APP)
    async def get_security_config(self) -> SecurityConfig:
        return load_security_config()

    redis_session = provide(
        RedisSessionRepository, scope=Scope.REQUEST, provides=SessionRepositoryProtocol
    )
    uow = provide(UoW, scope=Scope.REQUEST, provides=UoWProtocol)
    password_manager = provide(
        PasswordManager, scope=Scope.APP, provides=PasswordManagerProtocol
    )
    cookie_id_provider = provide(
        CookieIdProvider, scope=Scope.REQUEST, provides=IdProviderProtocol
    )

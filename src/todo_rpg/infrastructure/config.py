from dataclasses import dataclass
from pathlib import Path

from dature import EnvFileSource, EnvSource, F, Toml10Source, load
from dature.fields.secret_str import SecretStr
from sqlalchemy.engine import URL

_ENV_FILE = Path(__file__).parents[3] / ".env"
_TOML_FILE = Path(__file__).parents[3] / "config.toml"


@dataclass
class DatabaseConfig:
    host: str
    port: int
    name: str
    username: str
    password: SecretStr

    @property
    def db_url(self) -> URL:
        return URL.create(
            drivername="postgresql+asyncpg",
            username=self.username,
            password=self.password.get_secret_value(),
            host=self.host,
            port=self.port,
            database=self.name,
        )


@dataclass
class RedisConfig:
    host: str
    port: int
    encoding: str


@dataclass
class SessionConfig:
    cookie_secure: bool
    max_age: int


@dataclass
class SecurityConfig:
    pepper: SecretStr
    hashed_password: SecretStr
    time_cost: int = 1
    memory_cost: int = 64 * 1024
    parallelism: int = 2


@dataclass
class Config:
    database: DatabaseConfig
    redis: RedisConfig
    session: SessionConfig
    security: SecurityConfig


def load_database_config():
    database = load(
        Toml10Source(file=_TOML_FILE, prefix="database"),
        EnvFileSource(
            file=_ENV_FILE,
            field_mapping={F[DatabaseConfig].password: "DB_PASSWORD"},
            skip_if_missing=True,
        ),
        EnvSource(prefix="DB_"),
        schema=DatabaseConfig,
    )
    return database


def load_redis_config():
    redis = load(
        Toml10Source(file=_TOML_FILE, prefix="redis"),
        EnvSource(prefix="REDIS_"),
        schema=RedisConfig,
    )
    return redis


def load_session_config():
    session = load(
        Toml10Source(file=_TOML_FILE, prefix="session"), schema=SessionConfig
    )
    return session


def load_security_config():
    field_mapping = {
        F[SecurityConfig].pepper: "PEPPER",
        F[SecurityConfig].hashed_password: "HASHED_PASSWORD",
    }
    security = load(
        EnvFileSource(
            file=_ENV_FILE,
            field_mapping=field_mapping,
            skip_if_missing=True,
        ),
        EnvSource(field_mapping=field_mapping),
        schema=SecurityConfig,
    )
    return security


def load_config():
    database = load_database_config()
    redis = load_redis_config()
    session = load_session_config()
    security = load_security_config()
    config = Config(database=database, redis=redis, session=session, security=security)
    return config

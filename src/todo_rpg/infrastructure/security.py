from asyncio import to_thread

from passlib.hash import argon2

from todo_rpg.application.interfaces import PasswordManagerProtocol
from todo_rpg.infrastructure.config import SecurityConfig


class PasswordManager(PasswordManagerProtocol):
    def __init__(self, config: SecurityConfig):
        self.time_cost = config.time_cost
        self.memory_cost = config.memory_cost
        self.parallelism = config.parallelism
        self.pepper = config.pepper.get_secret_value()
        self._dummy_hash = self._hash("dummy-password")

    async def hash_password(self, password: str) -> str:
        password_hash = await to_thread(
            argon2.using(
                time_cost=self.time_cost,
                memory_cost=self.memory_cost,
                parallelism=self.parallelism,
            ).hash,
            password + self.pepper,
        )
        return password_hash

    async def password_verify(self, password: str, password_hash: str) -> bool:
        return await to_thread(argon2.verify, password + self.pepper, password_hash)

    async def dummy_verify(self, password: str) -> None:
        """
        This function consumes time so that the response
        time cannot be used to determine whether a user exists.
        """
        await to_thread(argon2.verify, password + self.pepper, self._dummy_hash)

    def _hash(self, password: str) -> str:
        return argon2.using(
            time_cost=self.time_cost,
            memory_cost=self.memory_cost,
            parallelism=self.parallelism,
        ).hash(password + self.pepper)

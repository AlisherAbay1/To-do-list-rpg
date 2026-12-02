from passlib.hash import argon2

from todo_rpg.application.interfaces import PasswordManagerProtocol
from todo_rpg.infrastructure.config import SecurityConfig


class PasswordManager(PasswordManagerProtocol):
    def __init__(self, config: SecurityConfig):
        self.time_cost = config.time_cost
        self.memory_cost = config.memory_cost
        self.parallelism = config.parallelism
        self.pepper = config.pepper.get_secret_value()

    def hash_password(self, password: str):
        password_hash = argon2.using(
            time_cost=self.time_cost,
            memory_cost=self.memory_cost,
            parallelism=self.parallelism,
        ).hash(password + self.pepper)
        return password_hash

    def password_verify(self, password: str, password_hash: str):
        return argon2.verify(password + self.pepper, password_hash)

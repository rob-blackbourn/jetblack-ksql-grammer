from typing import override

from .statement import Statement


class AlterSystem(Statement):

    def __init__(self, config_name: str, value: str) -> None:
        self.config_name = config_name
        self.value = value

    def to_sql(self) -> str:
        return f"ALTER SYSTEM '{self.config_name}' = '{self.value}';"

    def __str__(self) -> str:
        return self.to_sql()

    def __repr__(self) -> str:
        return f"AlterSystem({self.config_name=},{self.value=})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, AlterSystem):
            return NotImplemented
        return (
            self.config_name == other.config_name and
            self.value == other.value
        )

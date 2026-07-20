from typing import Any, Self, Sequence

from .statement import Statement
from .utils import classname, is_token_of_type


class AlterSystem(Statement):

    def __init__(self, config_name: str, value: str) -> None:
        self.config_name = config_name
        self.value = value

    @classmethod
    def transform(cls, items: Sequence[Any]) -> Self:
        alter, system, name, equals, value, *rest = items

        assert is_token_of_type(alter, "ALTER")
        assert is_token_of_type(system, "SYSTEM")
        assert is_token_of_type(name, "STRING")
        assert is_token_of_type(equals, "EQ")
        assert is_token_of_type(value, "STRING")

        assert not rest, "No further tokens available"

        return cls(name.value[1:-1], value.value[1:-1])

    def __str__(self) -> str:
        return f"ALTER SYSTEM '{self.config_name}' = '{self.value}';"

    def __repr__(self) -> str:
        return (
            f"{classname(self)}("
            f"config_name={self.config_name!r},"
            f"value={self.value!r})"
        )

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, AlterSystem):
            return NotImplemented
        return (
            self.config_name == other.config_name and
            self.value == other.value
        )

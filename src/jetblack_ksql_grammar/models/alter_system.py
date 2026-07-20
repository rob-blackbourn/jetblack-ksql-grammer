from typing import Any, Self, Sequence

from lark import Token

from .statement import Statement


class AlterSystem(Statement):

    def __init__(self, config_name: str, value: str) -> None:
        self.config_name = config_name
        self.value = value

    @classmethod
    def transform(cls, inputs: Sequence[Any]) -> Self:
        alter, system, name, equals, value = inputs

        assert isinstance(alter, Token)
        assert alter.type == "ALTER"
        assert isinstance(system, Token)
        assert system.type == "SYSTEM"
        assert isinstance(name, Token)
        assert name.type == "STRING"
        assert isinstance(equals, Token)
        assert equals.type == "EQ"
        assert isinstance(value, Token)
        assert value.type == "STRING"

        return cls(name.value[1:-1], value.value[1:-1])

    def __str__(self) -> str:
        return f"ALTER SYSTEM '{self.config_name}' = '{self.value}';"

    def __repr__(self) -> str:
        return f"AlterSystem({self.config_name=},{self.value=})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, AlterSystem):
            return NotImplemented
        return (
            self.config_name == other.config_name and
            self.value == other.value
        )

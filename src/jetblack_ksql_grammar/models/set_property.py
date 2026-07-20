from typing import Any, Self, Sequence

from lark import Token

from .statement import Statement
from .utils import classname, is_token_of_type


class SetProperty(Statement):

    def __init__(self, config_name: str, value: str) -> None:
        self.config_name = config_name
        self.value = value

    @classmethod
    def transform(cls, items: Sequence[Any]) -> Self:
        set_token, config_name_token, equals_token, value_token = items

        assert is_token_of_type(set_token, "SET")
        assert is_token_of_type(config_name_token, "STRING")
        assert is_token_of_type(equals_token, "EQ")
        assert is_token_of_type(value_token, "STRING")

        return cls(
            config_name_token.value[1:-1],
            value_token.value[1:-1]
        )

    def __str__(self) -> str:
        return f"SET '{self.config_name}' = '{self.value}';"

    def __repr__(self) -> str:
        return (
            f"{classname(self)}("
            f"config_name={self.config_name!r},"
            f"value={self.value!r})"
        )

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, SetProperty):
            return NotImplemented
        return (
            self.config_name == other.config_name and
            self.value == other.value
        )

from typing import Any, Self

from lark import Token

from .statement import Statement


class SetProperty(Statement):

    def __init__(self, config_name: str, value: str) -> None:
        self.config_name = config_name
        self.value = value

    @classmethod
    def transform(cls, inputs: list[Any]) -> Self:
        set_token, config_name_token, equals_token, value_token = inputs

        assert isinstance(set_token, Token)
        assert set_token.type == "SET"
        assert isinstance(config_name_token, Token)
        assert config_name_token.type == "STRING"
        assert isinstance(equals_token, Token)
        assert equals_token.type == "EQ"
        assert isinstance(value_token, Token)
        assert value_token.type == "STRING"

        return cls(
            config_name_token.value[1:-1],
            value_token.value[1:-1]
        )

    def __str__(self) -> str:
        return f"SET '{self.config_name}' = '{self.value}';"

    def __repr__(self) -> str:
        return f"SetProperty({self.config_name=},{self.value=})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, SetProperty):
            return NotImplemented
        return (
            self.config_name == other.config_name and
            self.value == other.value
        )

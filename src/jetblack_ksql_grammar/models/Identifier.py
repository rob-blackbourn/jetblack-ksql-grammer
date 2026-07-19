from typing import Any, Self

from lark import Token


class Identifier:

    def __init__(self, name: str) -> None:
        self.name = name

    @classmethod
    def transform(cls, inputs: list[Any]) -> Self:
        identifier, *rest = inputs

        assert isinstance(identifier, Token)
        assert not rest

        assert identifier.type == "IDENTIFIER"

        return cls(
            identifier.value
        )

    def __str__(self) -> str:
        return self.name

    def __repr__(self) -> str:
        return f"Identifier(name={self.name!r})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Identifier):
            return NotImplemented
        return (
            self.name == other.name
        )

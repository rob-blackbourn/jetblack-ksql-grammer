from typing import Any, Self, Sequence

from lark import Token

from .utils import classname


class Identifier:

    def __init__(self, name: str, is_case_insensitive: bool) -> None:
        self.name = name
        self.is_case_insensitive = is_case_insensitive

    @classmethod
    def transform(cls, inputs: Sequence[Any]) -> Self:
        identifier, *rest = inputs

        assert isinstance(identifier, Token)
        assert not rest, "No further tokens expected"

        if identifier.type == 'IDENTIFIER':
            is_case_insensitive = True
            name = identifier.value
        elif identifier.type == 'BACKQUOTED_IDENTIFIER':
            is_case_insensitive = False
            name = identifier.value[1:-1]
        else:
            raise ValueError(f"Unexpected token type: {identifier.type}")

        return cls(
            name,
            is_case_insensitive
        )

    def __str__(self) -> str:
        return self.name if self.is_case_insensitive else f"`{self.name}`"

    def __repr__(self) -> str:
        return (
            f"{classname(self)}("
            f"name={self.name!r},"
            f"is_case_insensitive={self.is_case_insensitive!r})"
        )

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Identifier):
            return NotImplemented
        return (
            self.name == other.name and
            self.is_case_insensitive == other.is_case_insensitive
        )

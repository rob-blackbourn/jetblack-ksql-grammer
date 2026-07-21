from typing import Any, Self, Sequence

from lark import Token

from .utils import classname
from .window_expression import WindowExpression


class WindowClause:

    def __init__(
            self,
            identifier: str | None,
            window_expression: WindowExpression
    ) -> None:
        self.identifier = identifier
        self.window_expression = window_expression

    @classmethod
    def transform(cls, items: Sequence[Any]) -> Self:
        item, *items = items

        identifier: str | None = None
        if isinstance(item, Token):
            assert item.type == 'IDENTIFIER'
            identifier = item.value
            item, *items = items

        assert isinstance(item, WindowExpression)

        return cls(identifier, item)

    def __str__(self) -> str:
        stmt = "WINDOW"
        if self.identifier:
            stmt += f" {self.identifier}"
        stmt += f" {self.window_expression}"
        return stmt

    def __repr__(self) -> str:
        return (
            f"{classname(self)}("
            f"identifier={self.identifier!r},"
            f"window_expression={self.window_expression!r})"
        )

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, WindowClause):
            return NotImplemented
        return (
            self.identifier == other.identifier and
            self.window_expression == other.window_expression
        )

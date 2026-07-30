from typing import Any, Self, Sequence

from lark import Token

from .select_item import SelectItem
from .utils import classname


class SelectSingle:

    def __init__(self, select_item: SelectItem, alias: str | None):
        self.select_item = select_item
        self.alias = alias

    @classmethod
    def transform(cls, items: Sequence[Any]) -> Self:
        select_item, *items = items
        assert isinstance(select_item, SelectItem)

        alias: str | None = None
        if items:
            token, *items = items
            assert isinstance(token, Token)
            if token.type == 'AS':
                token, *items = items
                assert isinstance(token, Token)
            assert token.type == 'IDENTIFIER'
            alias = token.value

        assert not items, "No more items expected"

        return cls(select_item, alias)

    def __str__(self) -> str:
        stmt = str(self.select_item)
        if self.alias:
            stmt += f" AS {self.alias}"
        return stmt

    def __repr__(self) -> str:
        return (
            f"{classname(self)}("
            f"select_item={self.select_item!r},"
            f"alias={self.alias!r})"
        )

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, SelectSingle):
            return NotImplemented
        return (
            self.select_item == other.select_item and
            self.alias == other.alias
        )

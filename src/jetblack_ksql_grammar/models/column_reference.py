from typing import Any, Self, Sequence

from .identifier import Identifier
from .select_single import SelectSingle
from .utils import classname


class ColumnReference(SelectSingle):

    def __init__(self, column_name: Identifier, alias: str | None) -> None:
        self.column_name = column_name
        self.alias = alias

    @classmethod
    def transform(cls, items: Sequence[Any]) -> Self:
        column_name, *rest = items

        alias: str | None = None
        if rest:
            alias, *rest = rest

        assert not rest, "No more items expected"

        return cls(column_name, alias)

    def __str__(self) -> str:
        stmt = str(self.column_name)
        if self.alias:
            stmt += f" AS {self.alias}"
        return stmt

    def __repr__(self) -> str:
        return (
            f"{classname(self)}("
            f"column_name={self.column_name!r},"
            f"alias={self.alias!r})"
        )

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ColumnReference):
            return NotImplemented
        return (
            self.column_name == other.column_name and
            self.alias == other.alias
        )

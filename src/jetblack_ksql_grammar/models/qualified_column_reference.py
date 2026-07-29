from typing import Any, Self, Sequence

from .identifier import Identifier
from .select_single import SelectSingle
from .utils import classname


class QualifiedColumnReference(SelectSingle):

    def __init__(
            self,
            source_name: Identifier,
            column_name: Identifier,
            alias: str | None
    ) -> None:
        self.source_name = source_name
        self.column_name = column_name
        self.alias = alias

    @classmethod
    def transform(cls, items: Sequence[Any]) -> Self:
        source_name, column_name, *rest = items
        assert isinstance(source_name, Identifier)
        assert isinstance(column_name, Identifier)

        alias: str | None = None
        if rest:
            alias, *rest = rest

        assert not rest, "No more items expected"

        return cls(source_name, column_name, alias)

    def __str__(self) -> str:
        stmt = f"{self.source_name}.{self.column_name}"
        if self.alias:
            stmt += f" AS {self.alias}"
        return stmt

    def __repr__(self) -> str:
        return (
            f"{classname(self)}("
            f"source_name={self.source_name!r},"
            f"column_name={self.column_name!r},"
            f"alias={self.alias!r})"
        )

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, QualifiedColumnReference):
            return NotImplemented
        return (
            self.source_name == other.source_name and
            self.column_name == other.column_name and
            self.alias == other.alias
        )

from typing import Any, Self, Sequence

from .identifier import Identifier
from .select_item import SelectItem
from .utils import classname


class QualifiedColumnReference(SelectItem):

    def __init__(
            self,
            source_name: Identifier,
            column_name: Identifier,
    ) -> None:
        self.source_name = source_name
        self.column_name = column_name

    @classmethod
    def transform(cls, items: Sequence[Any]) -> Self:
        source_name, column_name, *rest = items
        assert isinstance(source_name, Identifier)
        assert isinstance(column_name, Identifier)

        assert not rest, "No more items expected"

        return cls(source_name, column_name)

    def __str__(self) -> str:
        return f"{self.source_name}.{self.column_name}"

    def __repr__(self) -> str:
        return (
            f"{classname(self)}("
            f"source_name={self.source_name!r},"
            f"column_name={self.column_name!r})"
        )

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, QualifiedColumnReference):
            return NotImplemented
        return (
            self.source_name == other.source_name and
            self.column_name == other.column_name
        )

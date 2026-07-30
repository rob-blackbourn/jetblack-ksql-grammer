from typing import Any, Self, Sequence

from .identifier import Identifier
from .select_item import SelectItem
from .utils import classname


class ColumnReference(SelectItem):

    def __init__(self, column_name: Identifier) -> None:
        self.column_name = column_name

    @classmethod
    def transform(cls, items: Sequence[Any]) -> Self:
        column_name, *rest = items

        assert not rest, "No more items expected"

        return cls(column_name)

    def __str__(self) -> str:
        return str(self.column_name)

    def __repr__(self) -> str:
        return (
            f"{classname(self)}("
            f"column_name={self.column_name!r})"
        )

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ColumnReference):
            return NotImplemented
        return (
            self.column_name == other.column_name
        )

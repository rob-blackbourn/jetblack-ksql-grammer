from typing import Any, Self, Sequence

from lark import Token

from .select_item import SelectItem
from .utils import is_token_of_type


class SelectClause:

    def __init__(self, select_items: Sequence[SelectItem]) -> None:
        self.select_items = select_items

    @classmethod
    def transform(cls, items: Sequence[Any]) -> Self:
        select, *select_items = items
        assert is_token_of_type(select, 'SELECT')
        assert all(isinstance(item, SelectItem) for item in select_items)
        return cls(select_items)

    def __str__(self) -> str:
        items = ", ".join(
            str(select_item)
            for select_item in self.select_items
        )
        return f"SELECT {items}"

    def __repr__(self):
        return f"{self.__class__.__name__}(select_items={self.select_items!r})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, SelectClause):
            return NotImplemented
        return (
            len(self.select_items) == len(other.select_items) and
            all(
                lhs == rhs
                for lhs, rhs in zip(self.select_items, other.select_items)
            )
        )

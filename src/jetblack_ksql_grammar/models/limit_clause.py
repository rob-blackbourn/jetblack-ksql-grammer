from typing import Any, Self, Sequence

from .utils import classname, is_token_of_type


class LimitClause:

    def __init__(self, count: int) -> None:
        self.count = count

    @classmethod
    def transform(cls, inputs: Sequence[Any]) -> Self:
        limit, count = inputs
        assert is_token_of_type(limit, "LIMIT")
        assert is_token_of_type(count, "INT_VALUE")
        return cls(int(count.value))

    def __str__(self) -> str:
        return f"LIMIT {self.count}"

    def __repr__(self) -> str:
        return f"{classname(self)}({self.count=})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, LimitClause):
            return NotImplemented
        return (
            self.count == other.count
        )

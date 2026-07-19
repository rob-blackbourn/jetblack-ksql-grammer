from typing import Any, Self

from lark import Token


class LimitClause:

    def __init__(self, count: int) -> None:
        self.count = count

    @classmethod
    def transform(cls, inputs: list[Any]) -> Self:
        limit, count = inputs

        assert isinstance(limit, Token)
        assert limit.type == "LIMIT"

        assert isinstance(count, Token)
        assert count.type == "INT_VALUE"

        return cls(
            int(count.value)
        )

    def __str__(self) -> str:
        return f"LIMIT {self.count}"

    def __repr__(self) -> str:
        return f"LimitClause({self.count=})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, LimitClause):
            return NotImplemented
        return (
            self.count == other.count
        )

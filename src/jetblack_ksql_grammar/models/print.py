from typing import Any, Self

from lark import Token

from .identifier import Identifier
from .interval_clause import IntervalClause
from .limit_clause import LimitClause
from .query_statement import QueryStatement


class Print(QueryStatement):

    def __init__(
            self,
            resource_name: Identifier,
            from_beginning: bool,
            interval: IntervalClause | None,
            limit: LimitClause | None
    ) -> None:
        self.resource_name = resource_name
        self.from_beginning = from_beginning
        self.interval = interval
        self.limit = limit

    @classmethod
    def transform(cls, inputs: list[Any]) -> Self:
        keyword, identifier, *rest = inputs

        assert isinstance(keyword, Token) and keyword.type == "PRINT"
        assert isinstance(identifier, Identifier)

        if rest and isinstance(rest[0], IntervalClause):
            interval: IntervalClause | None = rest[0]
            rest = rest[1:]
        else:
            interval = None

        if rest and isinstance(rest[0], LimitClause):
            limit: LimitClause | None = rest[0]
            rest = rest[1:]
        else:
            limit = None

        return cls(identifier, False, interval, limit)

    def __str__(self) -> str:
        stmt = f"PRINT {self.resource_name}"
        if self.from_beginning:
            stmt += " FROM BEGINNING"
        if self.interval:
            stmt += f" {self.interval}"
        if self.limit is not None:
            stmt += f" {self.limit}"
        return f"{stmt};"

    def __repr__(self) -> str:
        return (
            "Print("
            f"resource_name={self.resource_name!r},"
            f"from_beginning={self.from_beginning!r},"
            f"interval={self.interval!r},"
            f"limit={self.limit!r})"
        )

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Print):
            return NotImplemented
        return (
            self.resource_name == other.resource_name and
            self.from_beginning == other.from_beginning and
            self.interval == other.interval and
            self.limit == other.limit
        )

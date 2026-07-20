from typing import Any, Self, Sequence

from .identifier import Identifier
from .interval_clause import IntervalClause
from .limit_clause import LimitClause
from .query_statement import QueryStatement
from .utils import classname, is_token_of_type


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
    def transform(cls, inputs: Sequence[Any]) -> Self:
        keyword, identifier, *rest = inputs

        assert is_token_of_type(keyword,  "PRINT")
        assert isinstance(identifier, Identifier)

        from_beginning = False
        interval: IntervalClause | None = None
        if rest and is_token_of_type(rest[0], 'FROM'):
            _, beginning, *rest = rest
            assert is_token_of_type(beginning, 'BEGINNING')
            from_beginning = True

        if rest and isinstance(rest[0], IntervalClause):
            interval, *rest = rest

        limit: LimitClause | None = None
        if rest and isinstance(rest[0], LimitClause):
            limit, *rest = rest

        assert not rest, "No further items expected"

        return cls(identifier, from_beginning, interval, limit)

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

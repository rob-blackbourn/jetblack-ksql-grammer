from typing import Any, Self, Sequence

from .emit_clause import EmitClause
from .from_clause import FromClause
from .group_by_clause import GroupByClause
from .having_clause import HavingClause
from .limit_clause import LimitClause
from .partition_by_clause import PartitionByClause
from .query_statement import QueryStatement
from .select_clause import SelectClause
from .utils import classname, index_of
from .where_clause import WhereClause
from .window_clause import WindowClause


class Query(QueryStatement):

    def __init__(
            self,
            select_clause: SelectClause,
            from_clause: FromClause,
            window_clause: WindowClause | None,
            where_clause: WhereClause | None,
            group_by_clause: GroupByClause | None,
            partition_by_clause: PartitionByClause | None,
            having_clause: HavingClause | None,
            emit_clause: EmitClause | None,
            limit_clause: LimitClause | None
    ) -> None:
        self.select_clause = select_clause
        self.from_clause = from_clause
        self.window_clause = window_clause
        self.where_clause = where_clause
        self.group_by_clause = group_by_clause
        self.partition_by_clause = partition_by_clause
        self.having_clause = having_clause
        self.emit_clause = emit_clause
        self.limit_clause = limit_clause

    @classmethod
    def transform(cls, items: Sequence[Any]) -> Self:
        select_clause, from_clause, *rest = items
        assert isinstance(select_clause, SelectClause)
        assert isinstance(from_clause, FromClause)

        candidate_types = [
            WindowClause,
            WhereClause,
            GroupByClause,
            PartitionByClause,
            HavingClause,
            EmitClause,
            LimitClause
        ]

        args = {
            WindowClause: None,
            WhereClause: None,
            GroupByClause: None,
            PartitionByClause: None,
            HavingClause: None,
            EmitClause: None,
            LimitClause: None
        }

        while rest:
            value, *rest = rest
            value_type = type(value)
            index = index_of(lambda x: value_type is x, candidate_types)
            if index == -1:
                raise ValueError("Unhandled type")
            args[value_type] = value
            candidate_types[index:]

        return cls(
            select_clause,
            from_clause,
            args[WindowClause],
            args[WhereClause],
            args[GroupByClause],
            args[PartitionByClause],
            args[HavingClause],
            args[EmitClause],
            args[LimitClause]
        )

    def __str__(self) -> str:
        return " ".join(
            str(clause)
            for clause in (
                self.select_clause,
                self.from_clause,
                self.window_clause,
                self.where_clause,
                self.group_by_clause,
                self.partition_by_clause,
                self.having_clause,
                self.emit_clause,
                self.limit_clause
            )
            if clause
        ) + ";"

    def __repr__(self):
        return (
            f"{classname(self)}("
            f"select_clause={self.select_clause!r},"
            f"from_clause={self.from_clause!r},"
            f"window_clause={self.window_clause!r},"
            f"where_clause={self.where_clause!r},"
            f"group_by_clause={self.group_by_clause!r}"
            f"partition_by_clause={self.partition_by_clause!r}"
            f"having_clause={self.having_clause!r},"
            f"emit_clause={self.emit_clause!r},"
            f"limit_clause={self.limit_clause!r})"
        )

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Query):
            return NotImplemented
        return (
            self.select_clause == other.select_clause and
            self.from_clause == other.from_clause and
            self.window_clause == other.window_clause and
            self.where_clause == other.where_clause and
            self.group_by_clause == other.group_by_clause and
            self.partition_by_clause == other.partition_by_clause and
            self.having_clause == other.having_clause and
            self.emit_clause == other.emit_clause and
            self.limit_clause == other.limit_clause
        )

from typing import Any, Self, Sequence, cast

from lark import Token

from .grace_period_clause import GracePeriodClause
from .retention_clause import RetentionClause
from .types import WindowUnit
from .utils import classname, is_token_of_type


class TumblingWindowExpression:

    def __init__(
            self,
            window_size: int,
            window_unit: WindowUnit,
            retention_clause: RetentionClause | None,
            grace_period_clause: GracePeriodClause | None
    ) -> None:
        self.window_size = window_size
        self.window_unit = window_unit
        self.retantion_clause = retention_clause
        self.grace_period_clause = grace_period_clause

    @classmethod
    def transform(cls, items: Sequence[Any]) -> Self:
        _, _, _, size_token, window_unit_token, *rest = items

        assert isinstance(size_token, Token)
        window_size = int(size_token.value)

        assert isinstance(window_unit_token, Token)
        window_unit = cast(WindowUnit, window_unit_token.value)

        retention_clause: RetentionClause | None = None
        if rest and isinstance(rest[1], RetentionClause):
            _, retention_clause, *rest = rest

        grace_period_clause: GracePeriodClause | None = None
        if rest and isinstance(rest[1], GracePeriodClause):
            _, grace_period_clause, *rest = rest

        _, *rest = rest
        assert not rest, "No furthe items expected"

        return cls(
            window_size,
            window_unit,
            retention_clause,
            grace_period_clause
        )

    def __str__(self) -> str:
        stmt = f"TUMBLING (SIZE {self.window_size} {self.window_unit}"

        if self.retantion_clause:
            stmt += f", {self.retantion_clause}"

        if self.grace_period_clause:
            stmt += f", {self.grace_period_clause}"

        stmt += ")"

        return stmt

    def __repr__(self) -> str:
        return (
            f"{classname(self)}("
            f"window_size={self.window_size!r},"
            f"window_unit={self.window_unit!r},"
            f"retantion_clause={self.retantion_clause!r},"
            f"grace_period_clause={self.grace_period_clause!r})"
        )

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, TumblingWindowExpression):
            return NotImplemented
        return (
            self.window_size == other.window_size and
            self.window_unit == other.window_unit and
            self.retantion_clause == other.retantion_clause and
            self.grace_period_clause == other.grace_period_clause
        )

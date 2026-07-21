from typing import Any, Self, Sequence, cast

from lark import Token

from .grace_period_clause import GracePeriodClause
from .retention_clause import RetentionClause
from .types import WindowUnit
from .utils import classname, is_token_of_type


class HoppingWIndowExpression:

    def __init__(
            self,
            window_size: int,
            window_unit: WindowUnit,
            advance_by_size: int,
            advance_by_unit: WindowUnit,
            retention_clause: RetentionClause | None,
            grace_period_clause: GracePeriodClause | None
    ) -> None:
        self.window_size = window_size
        self.window_unit = window_unit
        self.advance_by_size = advance_by_size
        self.advance_by_unit = advance_by_unit
        self.retention_clause = retention_clause
        self.grace_period_clause = grace_period_clause

    @classmethod
    def transform(cls, items: Sequence[Any]) -> Self:
        # HOPPING (SIZE 10 MINUTES
        _, _, _, size_token, unit_token, *rest = items

        assert isinstance(size_token, Token)
        assert size_token.type == 'INT_VALUE'
        window_size = int(size_token.value)

        assert isinstance(unit_token, Token)
        window_unit = cast(WindowUnit, unit_token.value)

        # , ADVANCE BY 10 MINUTES
        _, _, _, size_token, unit_token, *rest = rest

        assert isinstance(size_token, Token)
        assert size_token.type == 'INT_VALUE'
        advance_by_size = int(size_token.value)

        assert isinstance(unit_token, Token)
        advance_by_unit = cast(WindowUnit, unit_token.value)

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
            advance_by_size,
            advance_by_unit,
            retention_clause,
            grace_period_clause
        )

    def __str__(self) -> str:
        stmt = f"HOPPING (SIZE {self.window_size} {self.window_unit}"
        stmt = f", ADVANCE BY {self.advance_by_size} {self.advance_by_unit}"

        if self.retention_clause:
            stmt += f", {self.retention_clause}"

        if self.grace_period_clause:
            stmt += f", {self.grace_period_clause}"

        stmt += ")"

        return stmt

    def __repr__(self) -> str:
        return (
            f"{classname(self)}("
            f"window_size={self.window_size!r}"
            f"window_unit={self.window_unit!r}"
            f"advance_by_size={self.advance_by_size!r}"
            f"advance_by_unit={self.advance_by_unit!r}"
            f"retantion_clause={self.retention_clause!r},"
            f"grace_period_clause={self.grace_period_clause!r})"
        )

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, HoppingWIndowExpression):
            return NotImplemented
        return (
            self.window_size == other.window_size and
            self.window_unit == other.window_unit and
            self.advance_by_size == other.advance_by_size and
            self.advance_by_unit == other.advance_by_unit and
            self.retention_clause == other.retention_clause and
            self.grace_period_clause == other.grace_period_clause
        )

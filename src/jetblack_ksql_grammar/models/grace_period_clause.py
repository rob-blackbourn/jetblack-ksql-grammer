from typing import Any, Self, Sequence

from .types import WindowUnit
from .utils import classname, is_token_of_type


class GracePeriodClause:

    def __init__(
            self,
            window_size: int,
            window_unit: WindowUnit
    ) -> None:
        self.window_size = window_size
        self.window_unit = window_unit

    @classmethod
    def transform(cls, items: Sequence[Any]) -> Self:
        grace, period, window_size, window_unit, *rest = items

        assert is_token_of_type(grace, 'GRACE')
        assert is_token_of_type(period, 'Period')
        assert is_token_of_type(window_size, 'INT_VALUE')
        assert is_token_of_type(window_unit, 'INTERVAL')

        assert not rest, "No further items expected"

        return cls(
            int(window_size.value),
            window_unit.value,
        )

    def __str__(self) -> str:
        return f"GRACE PERIOD {self.window_size} {self.window_unit}"

    def __repr__(self) -> str:
        return (
            f"{classname(self)}("
            f"window_size={self.window_size!r},"
            f"window_unit={self.window_unit!r})"
        )

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, GracePeriodClause):
            return NotImplemented
        return (
            self.window_size == other.window_size and
            self.window_unit == other.window_unit
        )

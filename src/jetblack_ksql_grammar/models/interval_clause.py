from typing import Any, Literal, Self, Sequence

from .utils import classname, is_token_of_type


type IntervalType = Literal['INTERVAL', 'SAMPLE']


class IntervalClause:

    def __init__(
            self,
            interval_type: IntervalType,
            interval: int
    ) -> None:
        self.interval_type = interval_type
        self.interval = interval

    @classmethod
    def transform(cls, inputs: Sequence[Any]) -> Self:
        interval_type, interval = inputs

        assert is_token_of_type(interval_type, "INTERVAL")
        assert is_token_of_type(interval, "INT_VALUE")

        return cls(
            interval_type.value,
            int(interval.value)
        )

    def __str__(self) -> str:
        return f"{self.interval_type} {self.interval}"

    def __repr__(self) -> str:
        return (
            f"{classname(self)}("
            f"interval_type={self.interval_type!r},"
            f"interval={self.interval!r})"
        )

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, IntervalClause):
            return NotImplemented
        return (
            self.interval_type == other.interval_type and
            self.interval == other.interval
        )

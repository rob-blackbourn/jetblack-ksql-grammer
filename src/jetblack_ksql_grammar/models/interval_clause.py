from typing import Any, Literal, Self

from lark import Token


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
    def transform(cls, inputs: list[Any]) -> Self:
        interval_type, interval = inputs

        assert isinstance(interval_type, Token)
        assert interval_type.type == "INTERVAL"

        assert isinstance(interval, Token)
        assert interval.type == "INT_VALUE"

        return cls(
            interval_type.value,
            int(interval.value)
        )

    def __str__(self) -> str:
        return f"{self.interval_type} {self.interval}"

    def __repr__(self) -> str:
        return f"IntervalClause({self.interval_type=},{self.interval=})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, IntervalClause):
            return NotImplemented
        return (
            self.interval_type == other.interval_type and
            self.interval == other.interval
        )

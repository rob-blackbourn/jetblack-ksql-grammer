from typing import Literal


type IntervalType = Literal['INTERVAL', 'SAMPLE']


class IntervalClause:

    def __init__(
            self,
            interval_type: IntervalType,
            interval: int
    ) -> None:
        self.interval_type = interval_type
        self.interval = interval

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

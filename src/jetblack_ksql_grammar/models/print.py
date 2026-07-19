from .interval_clause import IntervalClause
from .limit_clause import LimitClause
from .statement import Statement


class Print(Statement):

    def __init__(
            self,
            resource_name: str,
            from_beginning: bool,
            interval: IntervalClause | None,
            limit: LimitClause | None
    ) -> None:
        self.resource_name = resource_name
        self.from_beginning = from_beginning
        self.interval = interval
        self.limit = limit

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
        return f"Print({self.resource_name=},{self.from_beginning=},{self.interval=},{self.limit=})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Print):
            return NotImplemented
        return (
            self.resource_name == other.resource_name and
            self.from_beginning == other.from_beginning and
            self.interval == other.interval and
            self.limit == other.limit
        )

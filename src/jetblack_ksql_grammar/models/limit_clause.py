class LimitClause:

    def __init__(
            self,
            count: int
    ) -> None:
        self.count = count

    def __str__(self) -> str:
        return f"LIMIT {self.count}"

    def __repr__(self) -> str:
        return f"LimitClause({self.count=})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, LimitClause):
            return NotImplemented
        return (
            self.count == other.count
        )

from typing import Any, Self, Sequence

from .relation import Relation
from .utils import classname, is_token_of_type


class FromClause:

    def __init__(self, relation: Relation) -> None:
        self.relation = relation

    @classmethod
    def transform(cls, items: Sequence[Any]) -> Self:
        from_token, *rest = items

        assert is_token_of_type(from_token, 'FROM')

        relation, *rest = rest
        assert isinstance(relation, Relation)

        assert not rest, "No further tokens expected"

        return cls(relation)

    def __str__(self) -> str:
        return f"FROM {self.relation}"

    def __repr__(self):
        return (
            f"{classname(self)}("
            f"relation={self.relation!r})"
        )

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, FromClause):
            return NotImplemented
        return (
            self.relation == other.relation
        )

from typing import Any, Self, Sequence

from .aliased_relation import AliasedRelation
from .relation import Relation
from .utils import classname


class RelationDefault(Relation):

    def __init__(self, relation: AliasedRelation) -> None:
        self.relation = relation

    @classmethod
    def transform(cls, items: Sequence[Any]) -> Self:
        relation, *rest = items
        assert isinstance(relation, AliasedRelation)
        assert not rest, "No further items expected"
        return cls(relation)

    def __str__(self) -> str:
        return str(self.relation)

    def __repr__(self):
        return f"{classname(self)}(relation={self.relation!r})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, RelationDefault):
            return NotImplemented
        return (
            self.relation == other.relation
        )

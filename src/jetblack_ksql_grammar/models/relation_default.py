from typing import Any, Self, Sequence, override

from .aliased_relation import AliasedRelation
from .relation import Relation
from .utils import transform_single_value


class RelationDefault(Relation):

    def __init__(self, relation: AliasedRelation) -> None:
        self.relation = relation

    @override
    @classmethod
    def transform(cls, items: Sequence[Any]) -> Self:
        relation, *rest = items
        assert isinstance(relation, AliasedRelation)
        assert not rest
        return cls(relation)

    def __str__(self) -> str:
        return str(self.relation)

    def __repr__(self):
        return f"{self.__class__.__name__}(relation={self.relation!r})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, RelationDefault):
            return NotImplemented
        return (
            self.relation == other.relation
        )

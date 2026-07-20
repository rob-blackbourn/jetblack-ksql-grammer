from typing import Any, Self, Sequence, override

from .relation import Relation


class JoinRelation(Relation):

    @override
    @classmethod
    def transform(cls, items: Sequence[Any]) -> Self:
        raise NotImplementedError()

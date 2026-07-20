from typing import Any, Self, Sequence

from .relation import Relation


class JoinRelation(Relation):

    @classmethod
    def transform(cls, items: Sequence[Any]) -> Self:
        raise NotImplementedError()

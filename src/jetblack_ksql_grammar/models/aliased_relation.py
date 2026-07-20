from typing import Any, Self, Sequence

from lark import Token

from .Identifier import Identifier


class AliasedRelation:

    def __init__(
            self,
            relation: Identifier,
            alias: Identifier | None
    ) -> None:
        self.relation = relation
        self.alias = alias

    @classmethod
    def transform(cls, inputs: Sequence[Any]) -> Self:
        relation, *rest = inputs

        assert isinstance(relation, Identifier)

        alias: Identifier | None = None
        if rest:
            if len(rest) == 1:
                alias, *rest = rest
                assert isinstance(alias, Identifier)
            elif len(rest) == 2:
                asterisk, alias, *rest = rest
                assert isinstance(alias, Identifier)
                assert isinstance(asterisk, Token)
                assert asterisk.type == "ASTERISK"
            else:
                raise ValueError(f"Invalid alias")

        assert not rest

        return cls(relation, alias)

    def __str__(self) -> str:
        stmt = str(self.relation)
        if self.alias:
            stmt = f"{stmt} AS {self.alias}"
        return stmt

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"relation={self.relation!r},"
            f"alias={self.alias!r})"
        )

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, AliasedRelation):
            return NotImplemented
        return (
            self.relation == other.relation and
            self.alias == other.alias
        )

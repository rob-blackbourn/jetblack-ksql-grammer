from typing import Any

from lark import Transformer, Token

from .models import (
    AlterSystem,
    IntervalClause,
    LimitClause,
    Print,
    SetProperty,
    UnsetProperty,
)


class KsqlTransformer(Transformer):

    def alter_system(self, tokens: list[Token]) -> AlterSystem:
        alter, system, name, equals, value = tokens

        assert alter.type == "ALTER"
        assert system.type == "SYSTEM"
        assert name.type == "STRING"
        assert equals.type == "EQ"
        assert value.type == "STRING"

        return AlterSystem(name.value[1:-1], value.value[1:-1])

    def command_statement(self, value):
        return value[0]

    def identifier(self, tokens: list[Token]) -> str:
        return tokens[0].value

    def interval_clause(self, value: list[Any]) -> IntervalClause:
        return IntervalClause.transform(value)

    def limit_clause(self, value: list[Any]) -> LimitClause:
        return LimitClause.transform(value)

    def print(self, tokens: list[Token | str | IntervalClause | LimitClause]) -> Print:

        keyword, identifier, *rest = tokens

        assert isinstance(keyword, Token) and keyword.type == "PRINT"
        assert isinstance(identifier, str)

        if rest and isinstance(rest[0], IntervalClause):
            interval: IntervalClause | None = rest[0]
            rest = rest[1:]
        else:
            interval = None

        if rest and isinstance(rest[0], LimitClause):
            limit: LimitClause | None = rest[0]
            rest = rest[1:]
        else:
            limit = None

        return Print(identifier, False, interval, limit)

    def query_statement(self, value):
        return value[0]

    def resource_name(self, tokens: list[str]) -> str:
        return tokens[0]

    def set_property(self, tokens: list[Token]) -> SetProperty:
        set, name, equals, value = tokens
        assert set.type == "SET"
        assert name.type == "STRING"
        assert equals.type == "EQ"
        assert value.type == "STRING"

        return SetProperty(name.value[1:-1], value.value[1:-1])

    def source_name(self, value: list[str]) -> str:
        return value[0]

    def statements(self, value):
        return value

    def unset_property(self, tokens: list[Token]) -> UnsetProperty:
        unset, name = tokens
        assert unset.type == "UNSET"
        assert name.type == "STRING"

        return UnsetProperty(name.value[1:-1])

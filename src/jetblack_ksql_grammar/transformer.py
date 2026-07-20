from typing import Any, Sequence

from lark import Transformer, Token

from .models import (
    AliasedRelation,
    AlterSystem,
    FromClause,
    Identifier,
    IntervalClause,
    LimitClause,
    Print,
    Query,
    QueryStatement,
    RelationDefault,
    SelectAll,
    SelectClause,
    SetProperty,
    UnsetProperty,
    transform_single_value
)


class KsqlTransformer(Transformer):

    def aliased_relation(self, items: Sequence[Any]) -> Any:
        return AliasedRelation.transform(items)

    def alter_system(self, items: Sequence[Any]) -> AlterSystem:
        return AlterSystem.transform(items)

    def command_statement(self, items: Sequence[Any]):
        return items[0]

    def from_clause(self, items: Sequence[Any]) -> FromClause:
        return FromClause.transform(items)

    def identifier(self, items: Sequence[Any]) -> Identifier:
        return Identifier.transform(items)

    def interval_clause(self, value: list[Any]) -> IntervalClause:
        return IntervalClause.transform(value)

    def limit_clause(self, value: list[Any]) -> LimitClause:
        return LimitClause.transform(value)

    def print(self, tokens: list[Any]) -> Print:
        return Print.transform(tokens)

    def query(self, items: Sequence[Any]) -> Query:
        return Query.transform(items)

    def query_statement(self, items: Sequence[Any]) -> QueryStatement:
        return transform_single_value(QueryStatement, items)

    def relation_default(self, items: Sequence[Any]) -> RelationDefault:
        return RelationDefault.transform(items)

    def relation_primary(self, inputs: Sequence[Any]) -> Identifier:
        return transform_single_value(Identifier, inputs)

    def resource_name(self, inputs: Sequence[Any]) -> str | Identifier:
        return transform_single_value(Identifier, inputs)

    def select_single(self, value: list[Any]) -> Any:
        return value[0]

    def select_struct_all(self, value: list[Any]) -> Any:
        return value[0]

    def select_table_all(self, value: list[Any]) -> Any:
        return value[0]

    def select_all(self, value: list[Any]) -> SelectAll:
        return SelectAll.transform(value)

    def select_clause(self, items: Sequence[Any]) -> SelectClause:
        return SelectClause.transform(items)

    def set_property(self, tokens: list[Token]) -> SetProperty:
        return SetProperty.transform(tokens)

    def source_name(self, inputs: Sequence[Any]) -> Identifier:
        return transform_single_value(Identifier, inputs)

    def statements(self, value):
        return value

    def unset_property(self, tokens: list[Token]) -> UnsetProperty:
        unset, name = tokens
        assert unset.type == "UNSET"
        assert name.type == "STRING"

        return UnsetProperty(name.value[1:-1])

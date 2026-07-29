from typing import Any, Sequence

from lark import Transformer, Token

from .models import (
    AliasedRelation,
    AlterSystem,
    ColumnReference,
    FromClause,
    GracePeriodClause,
    HoppingWIndowExpression,
    Identifier,
    IntervalClause,
    LimitClause,
    Print,
    QualifiedColumnReference,
    Query,
    QueryStatement,
    RelationDefault,
    RetentionClause,
    SelectAll,
    SelectClause,
    SelectSingle,
    SessionWindowExpression,
    SetProperty,
    TumblingWindowExpression,
    UnsetProperty,
    WindowClause,
    transform_single_value
)


class KsqlTransformer(Transformer):

    def aliased_relation(self, items: Sequence[Any]) -> Any:
        return AliasedRelation.transform(items)

    def alter_system(self, items: Sequence[Any]) -> AlterSystem:
        return AlterSystem.transform(items)

    def column_reference(self, items: Sequence[Any]) -> ColumnReference:
        return ColumnReference.transform(items)

    def command_statement(self, items: Sequence[Any]):
        return items[0]

    def from_clause(self, items: Sequence[Any]) -> FromClause:
        return FromClause.transform(items)

    def grace_period_clause(self, items: Sequence[Any]) -> GracePeriodClause:
        return GracePeriodClause.transform(items)

    def hopping_window_expression(self, items: Sequence[Any]) -> HoppingWIndowExpression:
        return HoppingWIndowExpression.transform(items)

    def identifier(self, items: Sequence[Any]) -> Identifier:
        return Identifier.transform(items)

    def interval_clause(self, value: Sequence[Any]) -> IntervalClause:
        return IntervalClause.transform(value)

    def limit_clause(self, value: Sequence[Any]) -> LimitClause:
        return LimitClause.transform(value)

    def print(self, tokens: Sequence[Any]) -> Print:
        return Print.transform(tokens)

    def qualified_column_reference(self, items: Sequence[Any]) -> QualifiedColumnReference:
        return QualifiedColumnReference.transform(items)

    def query(self, items: Sequence[Any]) -> Query:
        return Query.transform(items)

    def query_statement(self, items: Sequence[Any]) -> QueryStatement:
        return transform_single_value(QueryStatement, items)

    def relation_default(self, items: Sequence[Any]) -> RelationDefault:
        return RelationDefault.transform(items)

    def relation_primary(self, inputs: Sequence[Any]) -> Identifier:
        return transform_single_value(Identifier, inputs)

    def resource_name(self, inputs: Sequence[Any]) -> Identifier:
        return transform_single_value(Identifier, inputs)

    def retention_clause(self, items: Sequence[Any]) -> RetentionClause:
        return RetentionClause.transform(items)

    def select_single(self, items: Sequence[Any]) -> SelectSingle:
        return transform_single_value(SelectSingle, items)

    def select_struct_all(self, value: Sequence[Any]) -> Any:
        return value[0]

    def select_table_all(self, value: Sequence[Any]) -> Any:
        return value[0]

    def select_all(self, value: Sequence[Any]) -> SelectAll:
        return SelectAll.transform(value)

    def select_clause(self, items: Sequence[Any]) -> SelectClause:
        return SelectClause.transform(items)

    def session_window_expression(self, items: Sequence[Any]) -> SessionWindowExpression:
        return SessionWindowExpression.transform(items)

    def set_property(self, tokens: Sequence[Any]) -> SetProperty:
        return SetProperty.transform(tokens)

    def source_name(self, inputs: Sequence[Any]) -> Identifier:
        return transform_single_value(Identifier, inputs)

    def statements(self, value):
        return value

    def tumbling_window_expression(self, items: Sequence[Any]) -> TumblingWindowExpression:
        return TumblingWindowExpression.transform(items)

    def unset_property(self, items: Sequence[Any]) -> UnsetProperty:
        return UnsetProperty.transform(items)

    def window_clause(self, items: Sequence[Any]) -> WindowClause:
        return WindowClause.transform(items)

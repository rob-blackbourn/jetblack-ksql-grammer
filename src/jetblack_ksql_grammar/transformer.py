from typing import Any

from lark import Transformer, Token

from .models import (
    AlterSystem,
    CreateStreamStatement,
    DropConnectorStatement,
    DropStreamStatement,
    DropTableStatement,
    Fragment,
    IntervalClause,
    LimitClause,
    Print,
    SetProperty,
    UnsetProperty,
)
from .utils import as_int_or_float


def _is_fragment_type(value: Any, fragment: Fragment) -> bool:
    return isinstance(value, Fragment) and value == fragment


class KsqlFragmentTransformer(Transformer):

    _METHOD_NAMES = (
        "delete_topic",
        "drop_connector",
        "drop_stream",
        "drop_table",
        "if_exists",
        "if_not_exists",
        "or_replace",
    )

    def __init__(self, visit_tokens=True):
        super().__init__(visit_tokens)
        # All the methods do the same thing, so generate them.
        for method_name in self._METHOD_NAMES:
            setattr(self, method_name, self._to_fragment)

    def _to_fragment(self, tokens: list[Token]) -> Fragment:
        name = " ".join(token.type for token in tokens)
        return Fragment(name)


class KsqlTransformer(KsqlFragmentTransformer):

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

    def create_stream_statement(self, value) -> CreateStreamStatement:
        return CreateStreamStatement()

    def drop_connector_statement(self, value: list[Token | str]) -> DropConnectorStatement:
        item, *value = value
        assert _is_fragment_type(item, Fragment.DROP_CONNECTOR)

        item, *value = value
        if_exists = _is_fragment_type(item, Fragment.IF_EXISTS)
        if not if_exists:
            identifier = item
        else:
            identifier, *value = value

        return DropConnectorStatement(if_exists, identifier)

    def drop_stream_statement(self, value: list[Token | str]) -> DropStreamStatement:
        item, *value = value
        assert _is_fragment_type(item, Fragment.DROP_STREAM)

        item, *value = value
        if_exists = _is_fragment_type(item, Fragment.IF_EXISTS)
        if not if_exists:
            source_name = item
        else:
            source_name, *value = value

        delete_topic = (
            len(value) == 1 and
            _is_fragment_type(value[0], Fragment.DELETE_TOPIC)
        )

        return DropStreamStatement(if_exists, source_name, delete_topic)

    def drop_table_statement(self, value: list[Token | str]) -> DropTableStatement:
        item, *value = value
        assert _is_fragment_type(item, Fragment.DROP_TABLE)

        item, *value = value
        if_exists = _is_fragment_type(item, Fragment.IF_EXISTS)
        if not if_exists:
            source_name = item
        else:
            source_name, *value = value

        delete_topic = (
            len(value) == 1 and
            _is_fragment_type(value[0], Fragment.DELETE_TOPIC)
        )

        return DropTableStatement(if_exists, source_name, delete_topic)

    def identifier(self, tokens: list[Token]) -> str:
        return tokens[0].value

    def interval_clause(self, value: list[Token]) -> IntervalClause:
        interval_type, interval = value
        assert interval_type.type == "INTERVAL"
        assert interval.type == "INT_VALUE"
        return IntervalClause(
            interval_type.value,
            int(interval.value)
        )

    def limit_clause(self, value: list[Token]) -> LimitClause:
        limit, count = value
        assert limit.type == "LIMIT"
        assert count.type == "INT_VALUE"
        return LimitClause(
            int(count.value)
        )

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

from lark import Transformer, Token

from .models import (
    DropConnectorStatement,
    DropStreamStatement,
    DropTableStatement,
    Fragment
)


class KsqlFragmentTransformer(Transformer):

    _METHOD_NAMES = (
        "delete_topic",
        "drop_connector",
        "drop_stream",
        "drop_table",
        "if_exists",
    )

    def __init__(self, visit_tokens=True):
        super().__init__(visit_tokens)
        for method_name in self._METHOD_NAMES:
            setattr(self, method_name, self._to_fragment)

    def _to_fragment(self, tokens: list[Token]) -> Fragment:
        name = " ".join(token.type for token in tokens)
        return Fragment(name)


class KsqlTransformer(KsqlFragmentTransformer):

    def statements(self, value):
        return value

    def command_statement(self, value):
        return value[0]

    def drop_connector_statement(self, value: list[Fragment | str]) -> DropConnectorStatement:
        item, *value = value
        assert item == Fragment.DROP_CONNECTOR

        item, *value = value
        if_exists = item == Fragment.IF_EXISTS
        if not if_exists:
            identifier = item
        else:
            identifier, *value = value

        return DropConnectorStatement(if_exists, identifier)

    def drop_stream_statement(self, value: list[Fragment | str]) -> DropStreamStatement:
        item, *value = value
        assert item == Fragment.DROP_STREAM

        item, *value = value
        if_exists = item == Fragment.IF_EXISTS
        if not if_exists:
            source_name = item
        else:
            source_name, *value = value

        delete_topic = len(value) == 1 and value[0] == Fragment.DELETE_TOPIC

        return DropStreamStatement(if_exists, source_name, delete_topic)

    def drop_table_statement(self, value: list[Token | str]) -> DropTableStatement:
        item, *value = value
        assert item == Fragment.DROP_TABLE

        item, *value = value
        if_exists = item == Fragment.IF_EXISTS
        if not if_exists:
            source_name = item
        else:
            source_name, *value = value

        delete_topic = len(value) == 1 and value[0] == Fragment.DELETE_TOPIC

        return DropTableStatement(if_exists, source_name, delete_topic)

    def source_name(self, value: list[str]) -> str:
        return value[0]

    def identifier(self, tokens: list[Token]) -> str:
        return tokens[0].value

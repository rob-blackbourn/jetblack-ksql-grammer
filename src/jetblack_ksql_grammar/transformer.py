from typing import Any

from lark import Transformer, Token

from .models import (
    DropConnectorStatement,
    DropStreamStatement,
    DropTableStatement,
)


def _is_topic_type(value: Any, name: str) -> bool:
    return isinstance(value, Token) and value.type == name


class KsqlTransformer(Transformer):

    def statements(self, value):
        return value

    def command_statement(self, value):
        return value[0]

    def drop_connector_statement(self, value: list[Token | str]) -> DropConnectorStatement:
        item, *value = value
        assert _is_topic_type(item, "DROP_CONNECTOR")

        item, *value = value
        if_exists = _is_topic_type(item, "IF_EXISTS")
        if not if_exists:
            identifier = item
        else:
            identifier, *value = value

        return DropConnectorStatement(if_exists, identifier)

    def drop_stream_statement(self, value: list[Token | str]) -> DropStreamStatement:
        item, *value = value
        assert _is_topic_type(item, "DROP_STREAM")

        item, *value = value
        if_exists = _is_topic_type(item, "IF_EXISTS")
        if not if_exists:
            source_name = item
        else:
            source_name, *value = value

        delete_topic = (
            len(value) == 1 and
            _is_topic_type(value[0], "DELETE_TOPIC")
        )

        return DropStreamStatement(if_exists, source_name, delete_topic)

    def drop_table_statement(self, value: list[Token | str]) -> DropTableStatement:
        item, *value = value
        assert _is_topic_type(item, "DROP_TABLE")

        item, *value = value
        if_exists = _is_topic_type(item, "IF_EXISTS")
        if not if_exists:
            source_name = item
        else:
            source_name, *value = value

        delete_topic = (
            len(value) == 1 and
            _is_topic_type(value[0], "DELETE_TOPIC")
        )

        return DropTableStatement(if_exists, source_name, delete_topic)

    def source_name(self, value: list[str]) -> str:
        return value[0]

    def identifier(self, tokens: list[Token]) -> str:
        return tokens[0].value

from lark import Transformer, Token

from .models import (
    DropStreamStatement,
    DropTableStatement,
    Fragment
)


class KsqlFragmentTransformer(Transformer):

    def _to_fragment(self, tokens: list[Token]) -> Fragment:
        name = " ".join(token.type for token in tokens)
        return Fragment(name)

    def delete_topic(self, tokens: list[Token]) -> Fragment:
        return self._to_fragment(tokens)

    def drop_connector(self, tokens: list[Token]) -> Fragment:
        return self._to_fragment(tokens)

    def drop_stream(self, tokens: list[Token]) -> Fragment:
        return self._to_fragment(tokens)

    def drop_table(self, tokens: list[Token]) -> Fragment:
        return self._to_fragment(tokens)

    def if_exists(self, tokens: list[Token]) -> Fragment:
        return self._to_fragment(tokens)


class KsqlTransformer(KsqlFragmentTransformer):

    def statements(self, value):
        return value

    def command_statement(self, value):
        return value[0]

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

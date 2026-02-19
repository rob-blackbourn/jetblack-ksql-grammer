from typing import Any

from lark import Transformer, Token


class DropStatement:

    def __init__(
            self,
            if_exists: bool,
            source_name: str,
            delete_topic: bool,
    ) -> None:
        self.if_exists = if_exists
        self.source_name = source_name
        self.delete_topic = delete_topic

    def __eq__(self, value: Any) -> bool:
        return (
            isinstance(value, DropStatement) and
            self.if_exists == value.if_exists and
            self.source_name == value.source_name and
            self.delete_topic == value.delete_topic
        )

    def __str__(self) -> str:
        sql = "DROP STREAM "
        if self.if_exists:
            sql += "IF EXISTS "
        sql += self.source_name
        if self.delete_topic:
            sql += " DELETE TOPIC"
        return sql


class KsqlTransformer(Transformer):

    def statements(self, value):
        return value

    def command_statement(self, value):
        return value[0]

    def drop_statement(self, value: list[Token | str]) -> DropStatement:
        assert len(value) >= 3, "must be att least 'DROP STREAM <name>"
        a, b, *rest = value
        assert isinstance(a, Token) and a.type == 'DROP'
        assert isinstance(b, Token) and b.type == 'STREAM'

        if isinstance(rest[0], Token):
            assert len(value) >= 3
            c, d, *rest = rest
            assert isinstance(c, Token) and c.type == 'IF'
            assert isinstance(d, Token) and d.type == 'EXISTS'
            if_exists = True
        else:
            if_exists = False

        source_name, rest = rest[0], rest[1:]

        if len(rest) > 0:
            assert len(rest) == 2
            e, f = rest
            assert isinstance(e, Token) and e.type == 'DELETE'
            assert isinstance(f, Token) and f.type == 'TOPIC'
            delete_topic = True
        else:
            delete_topic = False

        return DropStatement(if_exists, source_name, delete_topic)

    def source_name(self, value: list[str]) -> str:
        return value[0]

    def identifier(self, tokens: list[Token]) -> str:
        return tokens[0].value

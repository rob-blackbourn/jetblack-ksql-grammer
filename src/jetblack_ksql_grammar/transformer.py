from lark import Transformer, Token

from .models import DropStreamStatement, DropTableStatement


class KsqlTransformer(Transformer):

    def statements(self, value):
        return value

    def command_statement(self, value):
        return value[0]

    def drop_stream(self, value: list[Token | str]) -> DropStreamStatement:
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

        return DropStreamStatement(if_exists, source_name, delete_topic)

    def drop_table(self, value: list[Token | str]) -> DropTableStatement:
        assert len(value) >= 3, "must be att least 'DROP STREAM <name>"
        a, b, *rest = value
        assert isinstance(a, Token) and a.type == 'DROP'
        assert isinstance(b, Token) and b.type == 'TABLE'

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

        return DropTableStatement(if_exists, source_name, delete_topic)

    def source_name(self, value: list[str]) -> str:
        return value[0]

    def identifier(self, tokens: list[Token]) -> str:
        return tokens[0].value

from lark import Lark

from jetblack_ksql_grammar import KSQL_GRAMMAR, KsqlTransformer

KSQL_PARSER = Lark(KSQL_GRAMMAR, start='statements')


def main() -> None:

    ksql = """\
drop STREAM foo;
DROP STREAM foo DELETE TOPIC;
DROP STREAM IF EXISTS foo;
DROP STREAM IF EXISTS foo DELETE TOPIC;
"""
    tree = KSQL_PARSER.parse(ksql)
    print(tree.pretty())

    transformer = KsqlTransformer()
    statements = transformer.transform(tree)
    for statement in statements:
        print(statement)


if __name__ == '__main__':
    main()

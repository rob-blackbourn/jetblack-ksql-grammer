from lark import Lark

from jetblack_ksql_grammar import KSQL_GRAMMAR

KSQL_PARSER = Lark(KSQL_GRAMMAR, start='statements')


def main() -> None:

    ksql = """\
SELECT
    s.security_id,
    s.description,
    c.ccy
FROM
    security AS s
INNER JOIN
    currency AS c
ON
    c.currency_id = s.currency_id;
"""
    tree = KSQL_PARSER.parse(ksql)
    print(tree.pretty())


if __name__ == '__main__':
    main()

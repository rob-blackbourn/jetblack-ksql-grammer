from lark import Lark

from jetblack_ksql_grammar import KSQL_GRAMMAR

KSQL_PARSER = Lark(KSQL_GRAMMAR, start='statements')


def main() -> None:

    ksql = """\
SELECT
    CASE
        WHEN orderunits < 2.0 THEN 'small'
        WHEN orderunits < 4.0 THEN 'medium'
        ELSE 'large'
    END AS case_result
FROM
    orders
EMIT
    CHANGES;
"""
    tree = KSQL_PARSER.parse(ksql)
    print(tree.pretty())


if __name__ == '__main__':
    main()

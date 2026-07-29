from lark import Lark

from jetblack_ksql_grammar import KSQL_GRAMMAR

KSQL_PARSER = Lark(KSQL_GRAMMAR, start='statements')


def main() -> None:

    ksql = """\
CREATE STREAM shipped_orders AS
    SELECT
        o.id as orderId,
        o.itemid as itemId,
        s.id as shipmentId,
        p.id as paymentId
    FROM
        orders o
    INNER JOIN
        payments p
    WITHIN
        1 HOURS
    ON
        p.id = o.id
    INNER JOIN
        shipments s
    WITHIN
        2 HOURS
    ON
        s.id = o.id;
"""
    tree = KSQL_PARSER.parse(ksql)
    print(tree.pretty())


if __name__ == '__main__':
    main()

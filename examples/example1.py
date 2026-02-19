from lark import Lark

from jetblack_ksql_grammar import KSQL_GRAMMAR

KSQL_PARSER = Lark(KSQL_GRAMMAR, start='statements')


def main() -> None:

    ksql = """\
CREATE STREAM riderLocations
(
    profileId VARCHAR,
    latitude DOUBLE,
    longitude DOUBLE
)
WITH (
    kafka_topic='locations',
    value_format='json', 
    partitions=1
);
"""
    tree = KSQL_PARSER.parse(ksql)
    print(tree.pretty())


if __name__ == '__main__':
    main()

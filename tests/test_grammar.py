"""Tests for grammar"""

from lark import Lark

from jetblack_ksql_grammar import (
    KSQL_GRAMMAR,
    KsqlTransformer,
)


def test_alter_system() -> None:

    ksql_parser = Lark(KSQL_GRAMMAR, start='statements')

    ksql = """\
ALTER SYSTEM 'auto.offset.reset' = 'earliest';
"""
    tree = ksql_parser.parse(ksql)
    transformer = KsqlTransformer()
    statements = transformer.transform(tree)
    assert len(statements) == 1
    statement = statements[0]
    assert str(statement) == ksql.strip()


def test_set() -> None:

    ksql_parser = Lark(KSQL_GRAMMAR, start='statements')

    ksql = """\
SET 'auto.offset.reset' = 'earliest';
"""
    tree = ksql_parser.parse(ksql)
    transformer = KsqlTransformer()
    statements = transformer.transform(tree)
    assert len(statements) == 1
    statement = statements[0]
    assert str(statement) == ksql.strip()


def test_unset() -> None:

    ksql_parser = Lark(KSQL_GRAMMAR, start='statements')

    ksql = """\
UNSET 'auto.offset.reset';
"""
    tree = ksql_parser.parse(ksql)
    transformer = KsqlTransformer()
    statements = transformer.transform(tree)
    assert len(statements) == 1
    statement = statements[0]
    assert str(statement) == ksql.strip()


def test_print() -> None:

    ksql_parser = Lark(KSQL_GRAMMAR, start='statements')

    ksql = """\
PRINT `topic` INTERVAL 5 LIMIT 100;
"""
    tree = ksql_parser.parse(ksql)
    transformer = KsqlTransformer()
    statements = transformer.transform(tree)
    assert len(statements) == 1
    statement = statements[0]
    assert str(statement) == ksql.strip()


def test_simple_pull_select_all() -> None:

    ksql_parser = Lark(KSQL_GRAMMAR, start='statements')

    ksql = """\
SELECT * FROM users;
"""
    tree = ksql_parser.parse(ksql)
    transformer = KsqlTransformer()
    statements = transformer.transform(tree)
    assert len(statements) == 1
    statement = statements[0]
    assert str(statement) == ksql.strip()


def test_tumbling_push_select_all() -> None:

    ksql_parser = Lark(KSQL_GRAMMAR, start='statements')

    ksql = """\
SELECT
    windowstart AS a,
    windowend,
    item_id,
    SUM(quantity, a)
  FROM orders
  WINDOW TUMBLING (SIZE 20 SECONDS)
  GROUP BY item_id
  EMIT CHANGES;
"""
    tree = ksql_parser.parse(ksql)
    transformer = KsqlTransformer()
    statements = transformer.transform(tree)
    assert len(statements) == 1
    statement = statements[0]
    assert str(statement) == ksql.strip()


def test_create_stream() -> None:

    ksql_parser = Lark(KSQL_GRAMMAR, start='statements')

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
    ksql_parser.parse(ksql)


def test_create_table() -> None:

    ksql_parser = Lark(KSQL_GRAMMAR, start='statements')

    ksql = """\
CREATE TABLE currentLocation
AS
    SELECT
        profileId,
        LATEST_BY_OFFSET(latitude) AS la,
        LATEST_BY_OFFSET(longitude) AS lo
    FROM
        riderlocations
    GROUP BY
        profileId
    EMIT CHANGES;
"""

    ksql_parser.parse(ksql)


def test_create_derived_table() -> None:

    ksql_parser = Lark(KSQL_GRAMMAR, start='statements')

    ksql = """\
-- Create the ridersNearMountainView table
CREATE TABLE ridersNearMountainView
AS
    SELECT
        ROUND(GEO_DISTANCE(la, lo, 37.4133, -122.1162), -1) AS distanceInMiles,
        COLLECT_LIST(profileId) AS riders,
        COUNT(*) AS count
    FROM
        currentLocation
    GROUP BY
        ROUND(GEO_DISTANCE(la, lo, 37.4133, -122.1162), -1);
"""

    ksql_parser.parse(ksql)


def test_create_push_query() -> None:

    ksql_parser = Lark(KSQL_GRAMMAR, start='statements')

    ksql = """\
SELECT
    *
FROM
    riderLocations
WHERE
    GEO_DISTANCE(latitude, longitude, 37.4133, -122.1162) <= 5
EMIT CHANGES;
"""

    ksql_parser.parse(ksql)


def test_insert_values() -> None:

    ksql_parser = Lark(KSQL_GRAMMAR, start='statements')

    ksql = """\
INSERT INTO riderLocations (profileId, latitude, longitude) VALUES ('c2309eec', 37.7877, -122.4205);
INSERT INTO riderLocations (profileId, latitude, longitude) VALUES ('18f4ea86', 37.3903, -122.0643);
INSERT INTO riderLocations (profileId, latitude, longitude) VALUES ('4ab5cbad', 37.3952, -122.0813);
INSERT INTO riderLocations (profileId, latitude, longitude) VALUES ('8b6eae59', 37.3944, -122.0813);
INSERT INTO riderLocations (profileId, latitude, longitude) VALUES ('4a7c7b41', 37.4049, -122.0822);
INSERT INTO riderLocations (profileId, latitude, longitude) VALUES ('4ddad000', 37.7857, -122.4011);
"""

    ksql_parser.parse(ksql)


def test_pull_query() -> None:

    ksql_parser = Lark(KSQL_GRAMMAR, start='statements')

    ksql = """\
SELECT * from ridersNearMountainView WHERE distanceInMiles <= 10;
"""

    ksql_parser.parse(ksql)


def test_pause() -> None:

    ksql_parser = Lark(KSQL_GRAMMAR, start='statements')

    ksql = """\
PAUSE ALL;
PAUSE QUERY1;
"""

    ksql_parser.parse(ksql)


def test_resume() -> None:

    ksql_parser = Lark(KSQL_GRAMMAR, start='statements')

    ksql = """\
RESUME ALL;
RESUME QUERY1;
"""

    ksql_parser.parse(ksql)


def test_simple_query() -> None:

    ksql_parser = Lark(KSQL_GRAMMAR, start='statements')

    ksql = """\
SELECT * FROM TEST1;
"""

    ksql_parser.parse(ksql)


def test_simple_query_with_alias() -> None:

    ksql_parser = Lark(KSQL_GRAMMAR, start='statements')

    ksql = """\
SELECT * FROM TEST1 t;
SELECT * FROM TEST1 AS t;
"""

    ksql_parser.parse(ksql)


def test_join_query() -> None:

    ksql_parser = Lark(KSQL_GRAMMAR, start='statements')

    ksql = """\
SELECT
    *
FROM
    test1
JOIN
    test1
ON
    test1.col1 = test2.col1;
"""

    ksql_parser.parse(ksql)


def test_join_query_with_aliases() -> None:

    ksql_parser = Lark(KSQL_GRAMMAR, start='statements')

    ksql = """\
SELECT
    *
FROM
    test1 a
JOIN
    test2 b
ON
    a.col1 = b.col1;

SELECT
    *
FROM
    test1 AS a
JOIN
    test2 AS b
ON
    a.col1 = b.col1;
"""

    ksql_parser.parse(ksql)


def test_select_struct_all() -> None:

    ksql_parser = Lark(KSQL_GRAMMAR, start='statements')

    ksql = """\
SELECT NESTED_ORDER_COL->* FROM NESTED_STREAM;
SELECT NESTED_ORDER_COL->ITEMINFO->* FROM NESTED_STREAM;
"""

    ksql_parser.parse(ksql)


def test_boolean_logical() -> None:

    ksql_parser = Lark(KSQL_GRAMMAR, start='statements')

    ksql = """\
SELECT
    10,
    col2,
    'test',
    2.5,
    true,
    -5
FROM
    test1
WHERE
    col1 = 10
AND
    col2 LIKE 'val'
OR
    col4 > 2.6;
"""

    ksql_parser.parse(ksql)


def test_select_hopping_window() -> None:

    ksql_parser = Lark(KSQL_GRAMMAR, start='statements')

    ksql = """\
SELECT
    itemid,
    SUM(orderunits)
FROM
    orders
WINDOW
    HOPPING (SIZE 30 SECOND, ADVANCE BY 5 SECONDS)
WHERE
    orderunits > 5
GROUP BY
    itemid;
"""

    ksql_parser.parse(ksql)


def test_select_session_window() -> None:

    ksql_parser = Lark(KSQL_GRAMMAR, start='statements')

    ksql = """\
SELECT
    itemid,
    SUM(orderunits)
FROM
    orders
WINDOW
    SESSION (30 SECOND)
WHERE
    orderunits > 5
GROUP BY
    itemid;
"""

    ksql_parser.parse(ksql)


def test_show() -> None:

    ksql_parser = Lark(KSQL_GRAMMAR, start='statements')

    ksql = """\
SHOW TOPICS;
SHOW TOPICS EXTENDED;
SHOW STREAMS;
SHOW STREAMS EXTENDED;
SHOW TABLES;
SHOW QUERIES;
SHOW PROPERTIES;
"""

    ksql_parser.parse(ksql)


def test_set_properties() -> None:

    ksql_parser = Lark(KSQL_GRAMMAR, start='statements')

    ksql = """\
SET 'auto.offset.reset' = 'earliest';
"""

    ksql_parser.parse(ksql)


def test_alter_system_properties() -> None:

    ksql_parser = Lark(KSQL_GRAMMAR, start='statements')

    ksql = """\
ALTER SYSTEM 'ksql.persistent.prefix' = 'test';
"""

    ksql_parser.parse(ksql)


def test_drop() -> None:

    ksql_parser = Lark(KSQL_GRAMMAR, start='statements')

    ksql = """\
DROP STREAM STREAM1;
DROP TABLE TABLE1;
DROP CONNECTOR CONNECTOR1;
DROP STREAM IF EXISTS STREAM1;
DROP TABLE IF EXISTS TABLE1;
"""

    ksql_parser.parse(ksql)


def test_insert_into() -> None:

    ksql_parser = Lark(KSQL_GRAMMAR, start='statements')

    ksql = """\
INSERT INTO
    test0
SELECT
    col0,
    col2,
    col3
FROM
    test1
WHERE
    col0 > 100;
"""

    ksql_parser.parse(ksql)

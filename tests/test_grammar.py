"""Tests for grammar"""

from lark import Lark

from jetblack_ksql_grammar import KSQL_GRAMMAR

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

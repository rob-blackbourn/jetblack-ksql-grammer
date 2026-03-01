from enum import StrEnum


class Fragment(StrEnum):
    DELETE_TOPIC = "DELETE TOPIC"
    DROP_CONNECTOR = "DROP CONNECTOR"
    DROP_STREAM = "DROP STREAM"
    DROP_TABLE = "DROP TABLE"
    IF_EXISTS = "IF EXISTS"

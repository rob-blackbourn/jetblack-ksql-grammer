from typing import Any


class DropStreamStatement:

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
            isinstance(value, DropStreamStatement) and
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
        return sql + ':'

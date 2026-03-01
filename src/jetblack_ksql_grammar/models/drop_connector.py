from typing import Any


class DropConnectorStatement:

    def __init__(
            self,
            if_exists: bool,
            source_name: str,
    ) -> None:
        self.if_exists = if_exists
        self.source_name = source_name

    def __eq__(self, value: Any) -> bool:
        return (
            isinstance(value, DropConnectorStatement) and
            self.if_exists == value.if_exists and
            self.source_name == value.source_name
        )

    def __str__(self) -> str:
        sql = "DROP CONNECTOR "
        if self.if_exists:
            sql += "IF EXISTS "
        sql += self.source_name
        return sql + ':'

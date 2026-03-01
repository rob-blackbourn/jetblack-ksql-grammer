from typing import Any


class DropConnectorStatement:

    def __init__(
            self,
            if_exists: bool,
            identifier: str,
    ) -> None:
        self.if_exists = if_exists
        self.identifier = identifier

    def __eq__(self, value: Any) -> bool:
        return (
            isinstance(value, DropConnectorStatement) and
            self.if_exists == value.if_exists and
            self.identifier == value.identifier
        )

    def __str__(self) -> str:
        sql = "DROP CONNECTOR "
        if self.if_exists:
            sql += "IF EXISTS "
        sql += self.identifier
        return sql + ':'

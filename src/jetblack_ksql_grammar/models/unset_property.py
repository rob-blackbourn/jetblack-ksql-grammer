from typing import override

from .statement import Statement


class UnsetProperty(Statement):

    def __init__(self, config_name: str) -> None:
        self.config_name = config_name

    @override
    def to_sql(self) -> str:
        return str(self)

    def __str__(self) -> str:
        return f"UNSET '{self.config_name}';"

    def __repr__(self) -> str:
        return f"UnsetProperty({self.config_name=})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, UnsetProperty):
            return NotImplemented
        return (
            self.config_name == other.config_name
        )

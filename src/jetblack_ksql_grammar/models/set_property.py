from typing import override

from .statement import Statement


class SetProperty(Statement):

    def __init__(self, config_name: str, value: str) -> None:
        self.config_name = config_name
        self.value = value

    @override
    def to_sql(self) -> str:
        return str(self)

    def __str__(self) -> str:
        return f"SET '{self.config_name}' = '{self.value}';"

    def __repr__(self) -> str:
        return f"SetProperty({self.config_name=},{self.value=})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, SetProperty):
            return NotImplemented
        return (
            self.config_name == other.config_name and
            self.value == other.value
        )

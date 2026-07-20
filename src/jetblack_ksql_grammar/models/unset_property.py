from typing import Any, Self, Sequence

from .statement import Statement
from .utils import classname, is_token_of_type


class UnsetProperty(Statement):

    def __init__(self, config_name: str) -> None:
        self.config_name = config_name

    @classmethod
    def transform(cls, items: Sequence[Any]) -> Self:
        unset, name, *rest = items
        assert is_token_of_type(unset, "UNSET")
        assert is_token_of_type(name, "STRING")
        assert not rest, "No further items expected"
        return cls(name.value[1:-1])

    def __str__(self) -> str:
        return f"UNSET '{self.config_name}';"

    def __repr__(self) -> str:
        return f"{classname(self)}(config_name={self.config_name!r})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, UnsetProperty):
            return NotImplemented
        return (
            self.config_name == other.config_name
        )

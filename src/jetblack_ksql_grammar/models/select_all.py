from typing import Any, Self, Sequence

from .select_item import SelectItem
from .utils import classname, is_token_of_type


class SelectAll(SelectItem):

    @classmethod
    def transform(cls, inputs: Sequence[Any]) -> Self:
        asterisk, *rest = inputs
        assert is_token_of_type(asterisk, "ASTERISK")
        assert not rest, "No further items expected"
        return cls()

    def __str__(self) -> str:
        return "*"

    def __repr__(self) -> str:
        return f"{classname(self)}()"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, SelectAll):
            return NotImplemented
        return True

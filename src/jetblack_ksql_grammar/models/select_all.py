from typing import Any, Self

from lark import Token

from .select_item import SelectItem


class SelectAll(SelectItem):

    @classmethod
    def transform(cls, inputs: list[Any]) -> Self:
        asterisk, *rest = inputs

        assert isinstance(asterisk, Token)
        assert asterisk.type == "ASTERISK"

        assert not rest

        return cls()

    def __str__(self) -> str:
        return "*"

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}()"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, SelectAll):
            return NotImplemented
        return True

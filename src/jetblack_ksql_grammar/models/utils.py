from collections.abc import Callable
from typing import Any, Iterable, Sequence

from lark import Token


def transform_single_value[T](cls: type[T], inputs: Sequence[Any]) -> T:
    value, *rest = inputs
    assert isinstance(value, cls)
    assert not rest
    return value


def is_token_of_type(value: Any, type: str) -> bool:
    return isinstance(value, Token) and value.type == type


def is_token_oneof_type(value: Any, types: Iterable[str]) -> bool:
    return isinstance(value, Token) and value.type in types


def index_of[T](predicate: Callable[[T], bool], iterable: Sequence[T]) -> int:
    for index, value in enumerate(iterable):
        if predicate(value):
            return index
    return -1


def classname[T: object](obj: T) -> str:
    return obj.__class__.__name__

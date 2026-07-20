from abc import ABCMeta, abstractmethod
from typing import Any, Self, Sequence


class Relation:

    @classmethod
    @abstractmethod
    def transform(cls, items: Sequence[Any]) -> Self:
        ...

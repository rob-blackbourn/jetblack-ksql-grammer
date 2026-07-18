from abc import ABCMeta, abstractmethod


class Statement(metaclass=ABCMeta):

    @abstractmethod
    def to_sql(self) -> str:
        ...

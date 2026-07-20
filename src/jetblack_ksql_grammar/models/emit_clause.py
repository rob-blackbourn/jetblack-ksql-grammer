from typing import Any, Literal, Self, Sequence

from .utils import classname, is_token_oneof_type

type OutputRefinement = Literal['CHANGES', 'FINAL']


class EmitClause:

    def __init__(self, output_refinement: OutputRefinement) -> None:
        self.output_refinement = output_refinement

    @classmethod
    def transform(cls, items: Sequence[Any]) -> Self:
        token, *rest = items
        assert is_token_oneof_type(token, ('CHANGES', 'FINAL'))
        assert not rest, "No further tokens expected"
        return cls(token.type)

    def __str__(self) -> str:
        return f"EMIT {self.output_refinement}"

    def __repr__(self):
        return (
            f"{classname(self)}("
            f"output_refinement={self.output_refinement!r})"
        )

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, EmitClause):
            return NotImplemented
        return (
            self.output_refinement == other.output_refinement
        )

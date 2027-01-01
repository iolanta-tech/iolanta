"""Quote the Tractatus from its knowledge graph."""

import re
from pathlib import Path

from pyoxigraph import NamedNode
from sparqld import Sparqld

_QUERY = Path(__file__).parent / "queries" / "tractatus-remark.rq"
_EDITION = "pears-mcguinness"
_PASSAGE = f"urn:tractatus:edition:{_EDITION}:en:"
_SITE = "https://tractatus.iolanta.tech"
_READER = f"{_SITE}/illustrated/?edition={_EDITION}#"
_SENTENCE_BOUNDARY = re.compile(r"(?<=[.!?])(?:—|\s+)(?=[(‘“A-Z])")


class RemarkNotFound(ValueError):
    """The graph has no such remark, or the remark no such sentence."""


class TractatusMacros:
    """Macros that quote the Pears & McGuinness translation."""

    def __init__(self, sparqld: Sparqld) -> None:
        self._sparqld = sparqld

    def tractatus_text(self, number: str, sentence: int | None = None) -> str:
        """Return the text of a remark, or of one sentence, counted from 1."""
        solutions = self._sparqld.query(
            _QUERY.read_text(),
            passage=NamedNode(f"{_PASSAGE}{number}"),
        )
        texts = [solution["text"].value for solution in solutions]
        if len(texts) != 1:
            raise RemarkNotFound(number)
        if sentence is None:
            return texts[0]

        sentences = _SENTENCE_BOUNDARY.split(texts[0])
        if sentence not in range(1, len(sentences) + 1):
            raise RemarkNotFound(f"{number}, sentence {sentence}")
        return sentences[sentence - 1]

    def tractatus(self, number: str, sentence: int | None = None) -> str:
        """Quote a remark, or one sentence of it, with a link to the remark."""
        text = self.tractatus_text(number, sentence).removesuffix(".")
        return f'"{text}" ({self.tractatus_link(number)})'

    def tractatus_link(self, *numbers: str) -> str:
        """Link to remarks, after a check that each of them exists."""
        return ", ".join(map(self._link, numbers))

    def _link(self, number: str) -> str:
        self.tractatus_text(number)
        return f"[{number}]({_READER}{number})"

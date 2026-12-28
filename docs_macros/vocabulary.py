"""Describe vocabulary terms with data from sparqld."""

import re
from itertools import groupby
from operator import attrgetter
from pathlib import Path

from jinja2 import Environment, FileSystemLoader
from pydantic import BaseModel
from pyoxigraph import NamedNode
from sparqld import Sparqld

_DIRECTORY = Path(__file__).parent


class NoDescriptionFound(ValueError):
    """The sparqld dataset does not describe the resource."""


class RelatedTerm(BaseModel):
    """A class that a datatype is linked to."""

    relation: str
    uri: str
    label: str | None = None

    @property
    def title(self) -> str:
        """Label of the term, or the last segment of its IRI."""
        return self.label or local_name(self.uri)


class DatatypeDescription(BaseModel):
    """Label and comment of a datatype."""

    label: str
    comment: str | None = None


class OntologyTerm(BaseModel):
    """A term of an ontology, with the group it belongs to."""

    uri: str
    group: str | None = None
    group_title: str | None = None
    label: str | None = None
    comment: str | None = None
    icon: str | None = None

    @property
    def title(self) -> str:
        """Label of the term, or the last segment of its IRI."""
        return self.label or local_name(self.uri)


def local_name(iri: str) -> str:
    """Return the last non-empty segment of an IRI."""
    return re.split("[/#]", iri.rstrip("/#"))[-1]


class VocabularyMacros:
    """Macros that describe vocabularies found in the sparqld dataset."""

    def __init__(self, sparqld: Sparqld) -> None:
        self._sparqld = sparqld
        self._templates = Environment(
            loader=FileSystemLoader(_DIRECTORY / "templates"),
            autoescape=False,
        )

    def datatype(self, iri: str) -> str:
        """Render the label, classes and comment of a datatype."""
        descriptions = self._select("datatype.rq", iri)
        if not descriptions:
            raise NoDescriptionFound(iri)

        related = [
            RelatedTerm.model_validate(row)
            for row in self._select("datatype-related.rq", iri)
        ]
        return self._templates.get_template("datatype.jinja2.md").render(
            datatype=DatatypeDescription.model_validate(descriptions[0]),
            types=[term for term in related if term.relation == "type"],
            superclasses=[term for term in related if term.relation == "superclass"],
        )

    def ontology(self, iri: str) -> str:
        """Render the terms of an ontology as cards, by term group."""
        terms = [
            OntologyTerm.model_validate(row) for row in self._select("ontology.rq", iri)
        ]
        if not terms:
            raise NoDescriptionFound(iri)

        return self._templates.get_template("ontology.jinja2.md").render(
            groups=[list(group) for _, group in groupby(terms, attrgetter("group"))],
        )

    def _select(self, query_name: str, iri: str) -> list[dict[str, str]]:
        """Run a stored SELECT query with `?iri` bound, omitting unbound values."""
        query = (_DIRECTORY / "queries" / query_name).read_text()
        solutions = self._sparqld.query(query, iri=NamedNode(iri))
        names = [projection.value for projection in solutions.variables]
        return [
            {
                name: term.value
                for name, term in zip(names, solution, strict=True)
                if term is not None
            }
            for solution in solutions
        ]

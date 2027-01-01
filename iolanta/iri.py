"""Normalization of IRIs that come from RDF documents."""

import re
from urllib.parse import quote, unquote, unquote_to_bytes

from rdflib import URIRef
from rdflib.util import _iri2uri

_PERCENT_ESCAPES = re.compile("(?:%[0-9A-Fa-f]{2})+")


def _normalize_percent_escapes(escapes: re.Match[str]) -> str:
    """Decode unreserved and non-ASCII characters; keep other escapes."""
    octets = unquote_to_bytes(escapes.group())
    try:
        characters = octets.decode()
    except UnicodeDecodeError:
        return quote(octets, safe="")

    return "".join(
        quote(character, safe="") if character.isascii() else character
        for character in characters
    )


def normalize_iri(iri: str) -> URIRef:
    """
    Build a URIRef from an RDF IRI string.

    Equivalent spellings of an http(s) IRI give the same URIRef: percent escapes
    are normalized as RFC 3986 (section 6.2.2) describes, and characters that
    rdflib Turtle/N3 rejects, such as spaces, are encoded. Escaped delimiters
    stay escaped, because ``a%2Fb`` and ``a/b`` are different IRIs.

    ``file:`` IRIs are decoded, to match the nodes that Iolanta builds from
    unencoded paths.
    """
    if iri.startswith("file:"):
        return URIRef(unquote(iri))

    return URIRef(
        _iri2uri(_PERCENT_ESCAPES.sub(_normalize_percent_escapes, iri)),
    )

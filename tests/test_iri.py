"""Tests for `iolanta.iri`."""

import pytest

from iolanta.iri import normalize_iri

ARMENIAN_IRI = "http://example.org/%D5%A5%D5%BD"


@pytest.mark.parametrize(
    "iri",
    [
        "http://example.org/a%2Fb",
        "http://example.org/a%23b",
        "http://example.org/a%3Fb",
        "http://example.org/a%2520b",
        "http://example.org/search?first=1%262",
        "http://example.org/page#c%2Fd",
        "urn:example:a%2Fb",
        "http://example.org/%FF%2F",
    ],
)
def test_iri_escaped_reserved_characters_are_kept(iri: str) -> None:
    """Decoding an escaped delimiter would produce a different IRI."""
    assert str(normalize_iri(iri)) == iri


@pytest.mark.parametrize(
    ("iri", "normalized"),
    [
        ("http://example.org/\u0565\u057d", ARMENIAN_IRI),
        (ARMENIAN_IRI, ARMENIAN_IRI),
        ("http://example.org/%d5%a5%d5%bd", ARMENIAN_IRI),
        ("http://example.org/a%2fb", "http://example.org/a%2Fb"),
        ("http://example.org/%7Euser", "http://example.org/~user"),
        ("http://%C3%A9.example/a", "http://xn--9ca.example/a"),
        ("http://\u00e9.example/a", "http://xn--9ca.example/a"),
    ],
)
def test_iri_equivalent_spellings_become_equal(iri: str, normalized: str) -> None:
    """Spellings that RFC 3986 calls equivalent give the same node."""
    assert str(normalize_iri(iri)) == normalized


def test_file_iri_is_decoded() -> None:
    """Iolanta builds ``file://`` nodes from paths without encoding them."""
    node = normalize_iri("file:///tmp/my%20data.yamlld")
    assert str(node) == "file:///tmp/my data.yamlld"

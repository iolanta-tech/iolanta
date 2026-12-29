from urllib.error import URLError

from rdflib import RDFS, ConjunctiveGraph, Literal, URIRef
from yaml_ld.errors import NoLinkedDataFoundInHTML

from iolanta.namespaces import IOLANTA
from iolanta.sparqlspace import processor
from iolanta.sparqlspace.processor import GlobalSPARQLProcessor, Loaded


def test_no_linked_data_html_is_marked_failed_and_not_retried(monkeypatch):
    source = URIRef('https://example.com/no-ld')
    calls = 0

    def fake_load_document(uri):
        nonlocal calls
        calls += 1
        raise NoLinkedDataFoundInHTML('No linked data fragments found in HTML')

    monkeypatch.setattr(processor.yaml_ld, 'load_document', fake_load_document)

    sparql_processor = GlobalSPARQLProcessor(graph=ConjunctiveGraph())

    assert isinstance(sparql_processor.load(source), Loaded)
    assert isinstance(sparql_processor.load(source), processor.Skipped)
    assert calls == 1
    assert sparql_processor._is_loaded(source)
    assert (
        source,
        processor.RDF.type,
        IOLANTA['failed'],
        source,
    ) in sparql_processor.graph


def test_dcmi_term_loads_namespace_document(monkeypatch):
    """DCMI terms load from the namespace RDF, not from the HTML term page."""
    source = URIRef('http://purl.org/dc/elements/1.1/title')
    parsed = []

    def fake_parse(graph, document):
        parsed.append(document)
        graph.add((source, RDFS.label, Literal('Title', lang='en')))
        return graph

    monkeypatch.setattr(processor.Graph, 'parse', fake_parse)

    sparql_processor = GlobalSPARQLProcessor(graph=ConjunctiveGraph())

    assert isinstance(sparql_processor.load(source), Loaded)
    assert parsed == [processor.find_dcmi_namespace_document(source)]
    assert (
        source,
        RDFS.label,
        Literal('Title', lang='en'),
        source,
    ) in sparql_processor.graph


def test_dcmi_term_is_marked_failed_when_unreachable(monkeypatch):
    """An unreachable DCMI document must not break loading."""
    source = URIRef('http://purl.org/dc/elements/1.1/title')

    def fake_parse(graph, document):
        raise URLError('unreachable')

    monkeypatch.setattr(processor.Graph, 'parse', fake_parse)

    sparql_processor = GlobalSPARQLProcessor(graph=ConjunctiveGraph())

    assert isinstance(sparql_processor.load(source), Loaded)
    assert isinstance(sparql_processor.load(source), processor.Skipped)
    assert (
        source,
        processor.RDF.type,
        IOLANTA['failed'],
        source,
    ) in sparql_processor.graph

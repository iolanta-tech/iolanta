# Linked data for the documentation site

`sparqld` reads these files when MkDocs builds the site. It does not download anything, so every remote context and vocabulary that a page needs has a copy here. `sparqld.toml` selects the sources.

## `contexts/`

Remote JSON-LD contexts that files under `docs/` refer to. A file that refers to a context without a copy here does not load. Add or refresh a copy with [vitrify](https://vitrify.iolanta.tech/context/):

```sh
vitrify context https://json-ld.org/contexts/person.jsonld --as yamlld > linked-data/contexts/person.yamlld
```

## `ontologies/`

W3C vocabularies, for the pages under `docs/reference/`:

| File | Source |
| --- | --- |
| `rdf.ttl` | <https://www.w3.org/1999/02/22-rdf-syntax-ns> |
| `rdfs.ttl` | <https://www.w3.org/2000/01/rdf-schema> |
| `owl.ttl` | <https://www.w3.org/2002/07/owl> |

Refresh a copy with `curl -L -H 'Accept: text/turtle' <source>`.

## `visualizations/`

Nanopublications that supply the term groups and icons for those vocabularies:

| File | Source |
| --- | --- |
| `rdf.trig` | <https://w3id.org/np/RAhcvyoztHSOUwEc5nRN1EUKjC-PQUzNQUXclOkB4_ZCM> |
| `rdfs.trig` | <https://w3id.org/np/RAoY6OgaWnz2XrcN65I1-ehZvRnzEowK0S7OXJddTiquI> |
| `owl.trig` | <https://w3id.org/np/RAZWVzk0nYHkkBr6ql7crPHdXbFxM4sN3UGtQA1IpMR-8> |

A nanopublication does not change. When a newer one supersedes it, download that one instead, with `Accept: application/trig`.

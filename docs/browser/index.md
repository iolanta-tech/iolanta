---
title: Iolanta browser
hide: [toc]
---

# Iolanta browser

A Linked Data browser for the terminal, and the Python library behind it.

```shell
pip install iolanta
```

- **Guides:** [write a nanopublication with an LLM](/howto/nanopublish-with-llm/)
- **Reference:** [command line, vocabulary & ontologies](/reference/)
- **Output datatypes:** [title](/datatypes/title/) · [fallback title](/datatypes/fallback-title/) · [JSON Lines](/datatypes/jsonl/) · [Mermaid](/datatypes/mermaid/) · [MkDocs Material](/datatypes/mkdocs-material/)
- **Plugins:** [Mermaid](/mermaid/) · [roadmap](/roadmap/)
- **Design:** [decisions](/blog/) · [ontology coursework](/blog/knowledge-graph-assignment/)
- **Source code:** [:fontawesome-brands-github: `iolanta-tech/iolanta`](https://github.com/iolanta-tech/iolanta)

## In the terminal

=== "Nanopublication"

    ```shell
    iolanta https://w3id.org/np/RA7OYmnx-3ln_AY233lElN01wSDJWDOXPz061Ah93EQ2I
    ```
    ![](/screenshots/w3id.org.np.ra7oymnx-3ln_ay233leln01wsdjwdoxpz061ah93eq2i.svg)

=== "ORCID Person Profile"

    ```shell
    iolanta https://orcid.org/0000-0002-1825-0097
    ```
    ![](/screenshots/orcid.org.0000-0002-1825-0097.svg)

=== "Ontology: RDF Schema"

    ```shell
    iolanta http://www.w3.org/2000/01/rdf-schema#
    ```
    ![](/screenshots/rdfs.svg)

=== "Term: `Person` from Friend of a Friend Ontology"

    ```shell
    iolanta https://xmlns.com/foaf/0.1/Person
    ```
    ![](/screenshots/foaf.svg)

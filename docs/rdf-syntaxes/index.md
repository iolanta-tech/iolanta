---
title: The more RDF ⇒ the better
description: RDF syntaxes based on different data formats do not compete with each other
icon: simple/semanticweb
hide: [toc]
---

# :simple-semanticweb: The more RDF ⇒ the better

> **[6.5](https://tractatus.iolanta.tech/illustrated/#6.5)** For an answer which cannot be expressed the question too cannot be expressed.
>
> — **Ludwig Wittgenstein**, [*Tractatus Logico-Philosophicus*](https://tractatus.iolanta.tech/illustrated/)
> {: style="text-align: right" }

## :material-help-circle-outline: Motivation

From time to time, I encounter discussions about which data format is the better base for a syntax of [:simple-semanticweb: RDF](https://www.w3.org/TR/rdf11-concepts/) *(Resource Description Framework)*, the data model of [Linked Data](https://www.w3.org/wiki/LinkedData):

- [:simple-toml: TOML](https://toml.io/) vs [:simple-yaml: YAML](https://yaml.org/)?
- [:fontawesome-solid-square-binary: BSON](https://bsonspec.org/) vs [:fontawesome-solid-square-binary: CBOR](https://cbor.io/)?
- …and so on

This post argues that such discussions may not be entirely productive.

## :simple-semanticweb: RDF

**RDF** is a very simple data model. A graph is a set of [triples](https://www.w3.org/TR/rdf11-concepts/#section-triples), each made of a subject, a predicate & an object: "Alice knows Bob". In RDF 1.1, only three kinds of things can take part:

<div class="grid cards" style="grid-template-columns: repeat(auto-fit, minmax(10rem, 1fr))" markdown>

-   :material-link-variant: __[IRI](https://www.w3.org/TR/rdf11-concepts/#section-IRIs)__

    ---

    Names a thing, & looks like a web address.

-   :material-format-quote-close: __[Literal](https://www.w3.org/TR/rdf11-concepts/#section-Graph-Literal)__

    ---

    Holds a value, such as a name or a date.

-   :material-circle-outline: __[Blank node](https://www.w3.org/TR/rdf11-concepts/#section-blank-nodes)__

    ---

    Stands for a thing without a name.

</div>

[RDF 1.2](https://www.w3.org/TR/rdf12-concepts/), not yet a [Recommendation](https://www.w3.org/policies/process/#RecsW3C), adds a fourth:

<div class="grid cards" style="grid-template-columns: 1fr" markdown>

-   :material-code-parentheses: __[Triple term](https://www.w3.org/TR/rdf12-concepts/#section-triple-terms)__

    ---

    Is a triple used as the object of another triple.

</div>

With this toolset, RDF aims to convey knowledge about this Multiverse.

RDF is not a silver bullet — it cannot be the best data model for every use case. Arguably, RDF can be described as a *lingua franca* — the intermediary model which facilitates communication among people & machines even if they speak many different data models, formats, & languages.

To that end, there are RDF *syntaxes* based on various data formats, through which it becomes straightforward to convey RDF semantics using native languages of systems which do not necessarily speak RDF.

Here is a small RDF graph in :material-turtle: [Turtle](https://www.w3.org/TR/turtle/):

<div class="grid" markdown>
<div markdown>
```turtle
--8<-- "docs/rdf-syntaxes/example.ttl"
```
</div>
<div markdown>
!!! success "Pro"
    - Well-suited for authoring RDF by hand or with an [LLM](https://en.wikipedia.org/wiki/Large_language_model)
    - Supports comments
    - Widely supported across RDF tooling
    - Concise, avoids repeating subjects & predicates

!!! failure "Contra"
    - Less familiar to developers outside the RDF community
</div>
</div>

The graph looks like this, with names as node labels:

```mermaid
--8<-- "docs/rdf-syntaxes/example.mmd"
```

In Turtle, `ex:alice` is an IRI shortened with a prefix, `a` means "has type", & `"Alice"@en` is a literal in English.

Turtle was made for RDF. Each syntax below carries this same graph in a format which a system may already speak.

## [JSON-LD](https://www.w3.org/TR/json-ld11/) <small>based on [:simple-json: JSON](https://www.json.org/)</small>

JSON-LD is useful when a system already speaks JSON & you want Linked Data semantics without leaving that ecosystem. Its [`@context`](https://www.w3.org/TR/json-ld11/#the-context) maps short names, such as `knows`, to IRIs.

<div class="grid" markdown>
<div markdown>
```json
--8<-- "docs/rdf-syntaxes/example.jsonld"
```
</div>
<div markdown>
!!! success "Pro"
    - Reads as ordinary JSON, which virtually every language & ecosystem supports
    - Embeddable in [:simple-html5: HTML](https://html.spec.whatwg.org/) `<script>` tags
    - Widely supported by search engines for structured data

!!! failure "Contra"
    - Comments not supported
    - Harder to write by hand or with an LLM
</div>
</div>

## [YAML-LD](https://w3c.github.io/yaml-ld/) <small>based on [:simple-yaml: YAML](https://yaml.org/)</small>

YAML-LD is useful when the same semantics should be carried in a format that is friendlier for manual authoring & configuration-oriented workflows. The [`@import`](https://www.w3.org/TR/json-ld11/#imported-contexts) line below loads a shared context, so that we can write `$id` & `$type` instead of the quoted `"@id"` & `"@type"`.

[YAML-LD in the wild](../yaml-ld/index.md#in-the-wild) shows how projects use it, & [:simple-markdown: Markdown-LD](../markdown-ld/index.md) puts it into the frontmatter of Markdown files.

```yaml
--8<-- "docs/rdf-syntaxes/example.yamlld"
```

!!! success "Pro"
    - Supports the full JSON-LD data model
    - Well-suited for authoring RDF by hand or with an LLM
    - Supports comments
    - YAML parsers available for most popular languages

!!! failure "Contra"
    - YAML 1.1 has implicit type coercions that surprise developers, such as the [Norway problem](https://www.bram.us/2022/01/11/yaml-the-norway-problem/)
        - YAML-LD requires YAML 1.2, which fixes this, but many popular libraries still default to 1.1

## [RDF/XML](https://www.w3.org/TR/rdf-syntax-grammar/) <small>based on [:material-xml: XML](https://www.w3.org/XML/)</small>

RDF/XML remains useful wherever XML tooling, storage, or institutional constraints are already present.

```xml
--8<-- "docs/rdf-syntaxes/example.rdf"
```

!!! success "Pro"
    - Over two decades of institutional adoption & tooling
    - [XSLT](https://www.w3.org/TR/xslt-30/), [XQuery](https://www.w3.org/TR/xquery-31/), [XPath](https://www.w3.org/TR/xpath-31/) & other XML-specific tools available

!!! failure "Contra"
    - Notoriously hard to read & write by hand or with an LLM
    - Cannot express every RDF graph: each property IRI has to end in a valid XML element name

## [CBOR-LD](https://w3c.github.io/cbor-ld/) <small>based on [:fontawesome-solid-square-binary: CBOR](https://cbor.io/)</small>

CBOR-LD is a binary format useful when bandwidth or storage is the constraint. Here is our JSON-LD example, encoded with the reference [:simple-javascript: JavaScript](https://developer.mozilla.org/en-US/docs/Web/JavaScript) implementation, [:fontawesome-brands-github: `digitalbazaar/cborld`](https://github.com/digitalbazaar/cborld). It takes 408 bytes, 36% less than the same JSON-LD without whitespace (636 bytes).

Most of what remains is the context. When the document refers to its context by URL instead, the example shrinks to 219 bytes. A *compression table*, which replaces known strings such as that URL with short numbers, brings it to 197 bytes. I measured this with a table of my own, not one from the public registry.

<div class="grid" markdown>
<div markdown>
{{ colored_bytes(docs / 'rdf-syntaxes/example.cborld') }}
</div>
<div markdown>
!!! success "Pro"
    - Smaller than JSON-LD, which helps to fit RDF into QR codes, barcodes, & constrained devices
    - Builds on the JSON-LD ecosystem: any JSON-LD document can be encoded
    - The `0xcb1d` CBOR tag in the first bytes identifies the format

!!! failure "Contra"
    - Binary — not human-readable or diffable
    - Not always the smallest: the Turtle example above takes 403 bytes
    - The reader needs the same contexts & compression tables, such as those in the [CBOR-LD registry](https://json-ld.github.io/cborld-registry/)
</div>
</div>

## :material-routes: Other ways to RDF

These syntaxes carry RDF too:

| Syntax | Based on | Use it to |
| --- | --- | --- |
| [RDFa](https://www.w3.org/TR/rdfa-core/) | :simple-html5: HTML & :material-xml: XML | Annotate the text of a web page |
| [N-Triples](https://www.w3.org/TR/n-triples/) | :material-text: Plain text | Exchange RDF line by line |
| [TriG](https://www.w3.org/TR/trig/) | :material-turtle: Turtle | Write several [named graphs](https://www.w3.org/TR/rdf11-concepts/#section-dataset) in one document |
| [HDT](https://www.w3.org/submissions/2011/SUBM-HDT-20110330/) | :fontawesome-solid-square-binary: Its own binary format | Publish large graphs in compressed form |

When the data already exists & was not written as RDF, a *mapping* converts it:

| Mapping | Converts from | Who defines the conversion |
| --- | --- | --- |
| [Direct Mapping](https://www.w3.org/TR/rdb-direct-mapping/) | :material-database: Relational databases | The specification |
| [R2RML](https://www.w3.org/TR/r2rml/) | :material-database: Relational databases | You |
| [CSV on the Web](https://www.w3.org/TR/csv2rdf/) | :material-file-delimited: [CSV](https://www.rfc-editor.org/rfc/rfc4180) & other tabular data | The specification; you can adjust it with metadata |
| [RML](https://rml.io/specs/rml/) | :simple-json: JSON, :material-xml: XML, :material-file-delimited: CSV & other sources | You |

## :material-bullseye-arrow: The point

RDF syntaxes extend the reach of RDF as a *lingua franca*: each serves the systems which already use its format.

Mathematically, an RDF syntax based on a data format *F* is a partial function from *D<sub>F</sub>*, the set of all documents in that format, to *R*, the set of all [RDF datasets](https://www.w3.org/TR/rdf11-concepts/#section-dataset). A dataset is a default graph & any number of named graphs, so a single graph is a dataset too:

*f<sub>F</sub>* : *D<sub>F</sub>* ⇀ *R*
{: style="text-align: center; font-size: 1.3em" }

It is partial because, for example, not every YAML document is valid YAML-LD. The result can also depend on more than the document: on its [base IRI](https://www.w3.org/TR/json-ld11/#base-iri), & on the remote contexts which it loads.

Ideally, the function is also *onto*: every dataset can be written in the format. JSON-LD [achieves this](https://www.w3.org/TR/json-ld11/#relationship-to-rdf) for RDF 1.1, but has no triple terms. RDF/XML cannot write even every RDF 1.1 graph.

A mapping in R2RML or RML is narrower: it converts one particular data source, not every document in a format.

The functions of different syntaxes start from different sets & arrive at the same one, so defining one takes nothing away from another. Together, they save work: direct conversion between 10 syntaxes takes 90 converters, one for each pair & direction, while conversion through RDF takes 20, a reader & a writer for each syntax. What remains is to agree on the vocabulary: RDF does not know that `name` in one source means `label` in another.

TOML & BSON could have RDF syntaxes of their own on the same terms. Not every format needs one, but the more widely-used formats have a well-specified RDF syntax, the better.

The [:fontawesome-brands-w3c: W3C](https://www.w3.org/) [JSON-LD Working Group](https://www.w3.org/groups/wg/json-ld/) is working on YAML-LD & CBOR-LD; both are still Working Drafts. If you would like to take part, anyone may join the [JSON-LD Community Group](https://www.w3.org/community/json-ld/).

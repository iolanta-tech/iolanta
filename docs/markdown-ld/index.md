---
title: Markdown-LD
description: Markdown-LD is Markdown with YAML-LD in its frontmatter. How do other formats compare?
icon: simple/markdown
hide: [toc]
---

# :simple-markdown: Markdown-LD

By **Markdown-LD**, I mean a [Markdown](https://commonmark.org/) file whose [frontmatter](https://jekyllrb.com/docs/front-matter/) is a valid [:simple-yaml: YAML-LD](../yaml-ld/index.md) document:

```markdown
--8<-- "docs/markdown-ld/.tractatus.md"
```

The frontmatter is for machines, & the body is for people. To get [:simple-semanticweb: RDF](../rdf-syntaxes/index.md), take the text between the `---` lines & process it as YAML-LD; the body is ignored:

```turtle
--8<-- "docs/markdown-ld/.tractatus.ttl"
```

As a graph, where the name of the author comes from [:simple-wikidata: Wikidata](https://www.wikidata.org/):

```mermaid
--8<-- "docs/markdown-ld/.tractatus.mmd"
```

No standard defines this format: [:material-github: json-ld/json-ld.org#940](https://github.com/json-ld/json-ld.org/issues/940) proposes to document it as a use case of YAML-LD.

## :material-page-layout-header: Formats with data in the frontmatter

On 1 January 2027, I checked whether the frontmatter in the published files & examples of each project is valid YAML-LD & yields triples. That takes a context, which may be in the file, or which the format may define to supply as [`expandContext`](https://www.w3.org/TR/json-ld11-api/#dom-jsonldoptions-expandcontext).

| Format | Approach | [Compliance](../yaml-ld/index.md) | Why |
| --- | --- | --- | --- |
| [Linked Markdown](https://linked-markdown.wazoo.dev/paper/paper.html) | Draft protocol: typed documents with [:simple-json: JSON-LD](https://www.w3.org/TR/json-ld11/) frontmatter, & links between them. | :white_check_mark:{ title="Compliant" } | The minimal example in the paper has its own `@context` & yields a triple. |
| [Enola's proposal](https://docs.enola.dev/specs/markdown-yamlld-frontmatter/) | RDF loaders read any Markdown frontmatter as YAML-LD. | :warning:{ title="Same definition, but the example does not load" } | The `@context` address in its example returns a web page & not a context. |
| DataBook<br>{{ github_repository('kurtcagle/databook') }} | Frontmatter plus typed code blocks, such as [Turtle](https://www.w3.org/TR/turtle/), [SPARQL](https://www.w3.org/TR/sparql11-query/) & [SHACL](https://www.w3.org/TR/shacl/). [:fontawesome-brands-github: `SPEC.md`](https://github.com/kurtcagle/databook/blob/main/spec/SPEC.md) maps the whole document to RDF. | :white_check_mark:{ title="Compliant; the context is supplied from outside" } | `@context` is optional, & the examples have none. With the DataBook context, all of them yield triples. |
| LOKF<br>{{ github_repository('nicholsn/lokf') }} | Draft semantic profile of OKF, [mapped to RDF](https://lokf.nolan-nichols.com/guide/markdown-to-rdf/). | :white_check_mark:{ title="Compliant; the context is supplied from outside" } | The files have no `@context`. With the LOKF context, all the examples yield triples. |
| [`sparqld`](https://sparqld.iolanta.tech/reference/formats/)<br>{{ github_repository('iolanta-tech/sparqld') }} | Serves a directory of files as a graph, & reads any YAML frontmatter as YAML-LD. | :white_check_mark:{ title="Compliant" } | Same definition as here. Some of its own files name built-in `urn:sparqld:…` contexts, which other processors cannot load. |
| Vault-LD<br>{{ github_repository('The-Knowledge-Graph-Guys/vault-ld') }} | One context for a whole vault of notes. | :warning:{ title="Links need an extra step" } | The vault supplies the context. Links such as `[[Chickpeas]]` are an extension: a YAML-LD processor does not resolve them to notes. See [how it compares to `sparqld`](https://sparqld.iolanta.tech/project/decisions/implement-live-file-backed-sparql-access-with/vault-ld/). |
| Open Knowledge Format (OKF)<br>{{ github_repository('open-knowledge-format/open-knowledge-format') }} | Knowledge bundles, where links & path fields form a graph. | :x:{ title="Not YAML-LD" } | [:fontawesome-brands-github: `SPEC.md`](https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md) v0.3 defines neither a context nor another mapping to RDF. LOKF adds the context. |
| Yurtle<br>{{ github_repository('Congruentsys/yurtle') }} | YAML or Turtle frontmatter, & `yurtle` blocks in the body. [:fontawesome-brands-github: `Congruentsys/yurtle-rdflib`](https://github.com/Congruentsys/yurtle-rdflib) parses it. | :x:{ title="Not YAML-LD" } | The format defines no context for the YAML, & the Turtle is not YAML. |
| Markdown-LD Knowledge Bank<br>{{ github_repository('lqdev/markdown-ld-kb') }}<br>{{ github_repository('managedcode/markdown-ld-kb') }} | Software which turns articles into RDF graphs. | :x:{ title="Not YAML-LD" } | The software maps the YAML to RDF by its own rules, without a context for it. |
| [`markdown_ld`](https://hexdocs.pm/markdown_ld/0.4.0/MarkdownLd.html) | [:simple-elixir: Elixir](https://elixir-lang.org/) library; extracts JSON-LD from a `jsonld` key in the frontmatter & from code blocks in the body. | :x:{ title="Not YAML-LD" } | [Its code](https://hexdocs.pm/markdown_ld/0.4.0/MarkdownLd.JSONLD.html) reads only the value of `jsonld`, as JSON. The frontmatter as a whole yields no triples. |

## :material-text-box-outline: Formats with data in the body

These annotate the text itself, so YAML-LD does not apply.

| Format | Approach |
| --- | --- |
| Markdown-LD<br>{{ github_repository('ozekik/markdown-ld') }} | Literate programming for Turtle & [TriG](https://www.w3.org/TR/trig/); compiles to Turtle or JSON-LD. |
| MD-LD<br>{{ github_repository('hubgit/md-ld') }} | Extends reference links to describe structured data; suggests the media type `application/ld+markdown`. |
| MD-LD<br>{{ github_repository('davay42/mdld-parse') }} | RDF annotations in the text, such as `{=iri}`. |
| DOT-LD<br>{{ github_repository('aws-samples/sample-dot-ld-knowledge-graph-syntax') }} | Entities as `[[Pump]]` & relations as `::rel ChillerSystem -> Pump [uses] ::`; its [:fontawesome-brands-github: `syntax-specification.md`](https://github.com/aws-samples/sample-dot-ld-knowledge-graph-syntax/blob/main/docs/syntax-specification.md#12-scope) leaves the translation to RDF out of scope. |
| {{ github_repository('tetherless-world/markdown-rdfa') }} | [:simple-python: Python](https://www.python.org/) Markdown extension for [RDFa Lite](https://www.w3.org/TR/rdfa-lite/); renders to [:simple-html5: HTML](https://html.spec.whatwg.org/). |
| {{ github_repository('iunera/json-ld-markdown') }} | Infers [Schema.org](https://schema.org/) JSON-LD from the structure & frontmatter of a document. |

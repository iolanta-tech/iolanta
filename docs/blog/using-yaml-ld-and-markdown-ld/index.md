---
title: What do YAML-LD and Markdown-LD mean?
description: Distinguish the W3C YAML-LD draft, project uses of YAML-LD, and Markdown-LD formats and conventions.
date: "2026-11-10"
hide: [navigation, toc]
---

# What do YAML-LD and Markdown-LD mean? <small>November 10, 2026</small>

In [“The more RDF mappings, the better”](/blog/2026-03-15-more-rdf-mappings/), I argued that widely used data formats benefit from well-specified RDF mappings. YAML-LD is one such mapping. The name “Markdown-LD,” however, is used for more than one project format and convention.

## YAML-LD has a specification

The name appears in the W3C specification and in project descriptions for several domains. These examples use YAML-LD for Linked Data; the projects do not establish separate definitions.

| Context | Meaning or use | Status and scope |
| --- | --- | --- |
| [W3C YAML-LD 1.0](https://www.w3.org/TR/yaml-ld-10/) | Conventions for serializing Linked Data as YAML, based on JSON-LD syntax, semantics, and APIs. | Working Draft on the Recommendation track; latest publication dated 24 October 2026 ([history](https://www.w3.org/standards/history/yaml-ld-10/)). |
| [:fontawesome-brands-github: `OBOFoundry/OBOFoundry.github.io`](https://github.com/OBOFoundry/OBOFoundry.github.io) | Calls its ontology metadata YAML-LD and describes compiling it to RDF/OWL with a generic translator and project context. | Project usage for ontology metadata. |
| [:fontawesome-brands-github: `metanorma/iso-ics-codes`](https://github.com/metanorma/iso-ics-codes) | Calls its JSON-LD-based YAML model syntax YAML-LD. | Project usage for machine-readable ICS code data. |
| [ACCORD BCRL](https://docs.accordproject.eu/process/) | Represents digitized building regulations as instances of the AEC3PO ontology, conventionally in YAML-LD; it also describes conversion to JSON-LD and Turtle. | Domain-specific project usage. |
| [Audio Commons ontology](https://www.eecs.qmul.ac.uk/~gyorgyf/files/papers/ceriani2023jws.pdf) | Describes its ontology source as “YAML-LD,” meaning JSON-LD serialized as YAML. | Ontology source format. |
| [MetaData4Ing](https://nfdi4ing.pages.rwth-aachen.de/metadata4ing/metadata4ing/1.5.0/index.html) | Lists YAML-LD alongside JSON-LD and Turtle as a serialization for research-data metadata. | One serialization option for the ontology’s metadata. |
| [YAML-LD Extended Profile](https://w3c.github.io/yaml-ld/extended-profile/) | Describes handling YAML-specific tags. | Informative profile within the W3C work, not a separate project meaning. |

## Markdown knowledge formats and RDF projects use different approaches

I found no shared registry for “Markdown-LD.” These projects span Markdown syntax, RDF tooling, and Markdown knowledge-bundle formats. Some define RDF mappings; others define linked content without an RDF mapping.

| Name or project | Approach | How the name applies |
| --- | --- | --- |
| [:fontawesome-brands-github: `ozekik/markdown-ld`](https://github.com/ozekik/markdown-ld) | Inline RDF syntax in Markdown, described as literate programming for Turtle/TriG; its compiler outputs Turtle or JSON-LD. | The project calls its syntax “Markdown-LD.” |
| [`sparqld` Markdown-LD](https://sparqld.iolanta.tech/reference/formats/) | Reads YAML-LD frontmatter from Markdown files and ignores the body. | A local `sparqld` input convention. |
| [:fontawesome-brands-github: `hubgit/md-ld`](https://github.com/hubgit/md-ld) | A “Markdown for Linked Data” syntax that extends Markdown reference links to describe structured data, with examples mapped to YAML, JSON-LD, and Turtle. | Calls itself **MD-LD** and suggests `application/ld+markdown`; it is distinct from other projects using MD-LD. |
| [:fontawesome-brands-github: `tetherless-world/markdown-rdfa`](https://github.com/tetherless-world/markdown-rdfa) | A Python Markdown extension for authoring RDFa Lite annotations that render to HTML. | A Markdown/RDFa integration, not named Markdown-LD. |
| [`markdown_ld` package](https://hexdocs.pm/markdown_ld/0.4.0/MarkdownLd.html) | An Elixir Markdown-processing library whose v0.4.0 changelog mentions JSON-LD extraction from code blocks and frontmatter and a draft “Markdown-LD Profile v0.1.” | Another project use of the name; Hex lists its last update as 25 August 2025 ([package](https://hex.pm/packages/markdown_ld)). |
| [:fontawesome-brands-github: `davay42/mdld-parse`](https://github.com/davay42/mdld-parse) | Embeds RDF annotations such as `{=iri}` in Markdown text. | Calls itself **MD-LD**, a distinct spelling and project. |
| [:fontawesome-brands-github: `iunera/json-ld-markdown`](https://github.com/iunera/json-ld-markdown) | Infers Schema.org JSON-LD from Markdown structure and frontmatter; an extended mode supports inline annotations. | A related Markdown-to-JSON-LD project, not named Markdown-LD. |
| [Linked Markdown Protocol](https://linked-markdown.wazoo.dev/paper/paper.html) | Defines typed Markdown documents with JSON-LD frontmatter and RDF processing rules. | Calls itself Linked Markdown (LMD); a separate draft protocol. |
| [:fontawesome-brands-github: `kurtcagle/databook`](https://github.com/kurtcagle/databook) | Markdown documents with YAML frontmatter and typed fenced blocks for RDF, SPARQL, and SHACL payloads. | A project format named DataBook. |
| Open Knowledge Format (OKF), [:fontawesome-brands-github: `GoogleCloudPlatform/open-knowledge-format`](https://github.com/GoogleCloudPlatform/open-knowledge-format) ([v0.2 specification](https://github.com/GoogleCloudPlatform/open-knowledge-format/blob/main/SPEC.md)) | Defines knowledge bundles as Markdown files with YAML frontmatter and links; consumers may treat links as directed edges in a graph view. | A separate knowledge-bundle format; it does not define an RDF mapping. |
| [LOKF Markdown-to-RDF guide](https://lokf.nolan-nichols.com/guide/markdown-to-rdf/) | Applies a semantic profile to Markdown metadata and generates JSON-LD for RDF processing. | A Markdown/RDF workflow under the LOKF name. |
| [:fontawesome-brands-github: `Congruentsys/yurtle`](https://github.com/Congruentsys/yurtle) | A project format for Markdown with YAML or Turtle frontmatter and RDF blocks; it provides an RDFLib parser. | A project-defined format named Yurtle. |
| [:fontawesome-brands-github: `lqdev/markdown-ld-kb`](https://github.com/lqdev/markdown-ld-kb), forked by [:fontawesome-brands-github: `managedcode/markdown-ld-kb`](https://github.com/managedcode/markdown-ld-kb) | Knowledge-bank software that processes Markdown articles into RDF/JSON-LD graphs. | “Markdown-LD Knowledge Bank” is a software project name, not a serialization definition. |
| [:fontawesome-brands-github: `The-Knowledge-Graph-Guys/vault-ld`](https://github.com/The-Knowledge-Graph-Guys/vault-ld) | A Markdown-vault format using YAML-LD frontmatter, with vault rules such as wiki-link resolution. | A related vault format, not a use of the name “Markdown-LD.” |
| [Enola’s Markdown YAML-LD Frontmatter proposal](https://docs.enola.dev/specs/markdown-yamlld-frontmatter/) | Proposes treating Markdown frontmatter YAML as YAML-LD in RDF loaders. | A public-review proposal with a descriptive name, not a Markdown-LD format. |

Despite the reversed spelling, `hubgit/md-ld` is distinct from both `ozekik/markdown-ld` and `sparqld`’s frontmatter convention.

For the `sparqld` structure, say **“Markdown with YAML-LD frontmatter.”** This states what the file contains without implying that “Markdown-LD” has one universal definition. When discussing `sparqld` specifically, identify “Markdown-LD” as its local name for that input convention.

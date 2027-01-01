---
title: YAML-LD
description: The W3C YAML-LD draft, & how the projects which use YAML-LD comply with it.
icon: simple/yaml
hide: [toc]
---

# :simple-yaml: YAML-LD

YAML-LD is one of the [:simple-semanticweb: RDF syntaxes based on a widely used data format](../rdf-syntaxes/index.md).

## :fontawesome-brands-w3c: The standard

[YAML-LD 1.0](https://www.w3.org/TR/yaml-ld-10/) is a [:fontawesome-brands-w3c: W3C](https://www.w3.org/) Working Draft on the Recommendation track ([history](https://www.w3.org/standards/history/yaml-ld-10/)). It defines a YAML-LD document as a [:simple-yaml: YAML](https://yaml.org/) document which converts to a valid [:simple-json: JSON-LD](https://www.w3.org/TR/json-ld11/) document, & adds rules such as these:

- YAML 1.2 with its [Core Schema](https://yaml.org/spec/1.2.2/#103-core-schema), so `2017-01-01` is a string & not a date;
- every mapping key is a string;
- no cycles through [anchors & aliases](https://yaml.org/spec/1.2.2/#3222-anchors-and-aliases).

The informative [Extended Profile](https://w3c.github.io/yaml-ld/extended-profile/) describes how to handle other YAML tags.

## :material-earth: In the wild

These projects say that they use YAML-LD. I ran their published files against the draft on 1 January 2027. All the files follow its YAML rules; the differences are in the JSON-LD part.

| Project | YAML-LD is used for | [Compliance](https://www.w3.org/TR/yaml-ld-10/) | Why |
| --- | --- | --- | --- |
| OBO Foundry<br>{{ github_repository('OBOFoundry/OBOFoundry.github.io') }} | Registry of ontologies: [:fontawesome-brands-github: `ontologies.yml`](https://github.com/OBOFoundry/OBOFoundry.github.io/blob/master/registry/ontologies.yml) | :white_check_mark:{ title="Compliant; the context is supplied from outside" } | The file has no `@context`; the project keeps it in [:fontawesome-brands-github: `context.jsonld`](https://github.com/OBOFoundry/OBOFoundry.github.io/blob/master/registry/context.jsonld). Supplied as [`expandContext`](https://www.w3.org/TR/json-ld11-api/#dom-jsonldoptions-expandcontext), with the base IRI, it yields 5371 triples. |
| Audio Commons<br>{{ github_repository('AudioCommons/ac-ontology') }} | Ontology source: [:fontawesome-brands-github: `src/`](https://github.com/AudioCommons/ac-ontology/tree/master/src) | :white_check_mark:{ title="Compliant; the context is supplied from outside" } | The `@context` in each file defines only the `ac` prefix. The build script supplies the terms as `expandContext`. |
| [ACCORD](https://docs.accordproject.eu/process/) | Building regulations ([Finland](https://docs.accordproject.eu/finland/), [Spain](https://docs.accordproject.eu/spain/)) | :warning:{ title="Converts, but to unintended IRIs" } | `@base` is outside `@context`, where JSON-LD [ignores it](https://www.w3.org/TR/json-ld11/#node-objects). Relative IRIs resolve against the address of the file instead. |
| ISO ICS codes<br>{{ github_repository('metanorma/iso-ics-codes') }} | Classification codes: [:fontawesome-brands-github: `yaml/`](https://github.com/metanorma/iso-ics-codes/tree/main/yaml) | :x:{ title="Cannot be processed" } | All 2722 files refer to contexts at `isoics.org`, which does not resolve. The project's README says so. |

[Metadata4Ing](https://zenodo.org/records/23535760) names YAML-LD as a possible format, but its release 1.5.0 has no YAML-LD files.

ACCORD's [:fontawesome-brands-github: `yaml2json.py`](https://github.com/Accord-Project/yaml-ld-tools/blob/main/yaml2json.py) reads YAML with [:simple-python: PyYAML](https://pyyaml.org/), which implements [YAML 1.1](https://yaml.org/spec/1.1/). It turns the `issued` date of both regulations into a date object, & then cannot write it as JSON.

For YAML-LD inside Markdown files, see [Markdown-LD](../markdown-ld/index.md).

---
title: "An ontology inside a coding harness"
hide: [toc]
---

# An ontology inside a coding harness

A user story, an architecture decision, a linter rule and a test usually live in separate places, and only people remember how they are related. What if a coding agent could query those relations?

[The slides](https://yeti.sh/software-development-backbone/slides/) work through one invented example, an invoice export. The story and the decision are written as [:simple-markdown: Markdown](https://commonmark.org/) with [:simple-yaml: YAML-LD](https://www.w3.org/TR/yaml-ld-10/) in the frontmatter. Together these statements form a graph, the ontology of the example. The decision establishes a boundary between layers of the code, and a linter reads that boundary from the graph and checks it.

The talk was prepared for the Semantic Backbone Council, October 22, 2026.

---
title: "Semantic backbones"
hide: [toc]
---

# Semantic backbones

A semantic backbone is a shared foundation that defines concepts and relationships, connects them to data, and makes their meaning available across systems. Several companies have built one, each with its own words for things that serve a similar purpose: [Palantir](https://www.palantir.com/docs/foundry/ontology/overview) has *object types* where [Neo4j](https://github.com/neo4j/ontology-graph-spec) has *node definitions*.

The [Semantic Backbones Crosswalk](https://yeti.sh/semantic-backbones/) puts four of them side by side: [Netflix UDA](https://github.com/Netflix-Skunkworks/uda), Palantir, [NVIDIA Auto Ontology](https://github.com/NVIDIA/auto-ontology) and Neo4j. It also follows one small requirement, that every order has a customer, through all four, to see how each one states it and whether it notices when the customer is missing.

---
title: Is the Tractatus an RDF graph?
description: Who has mapped Wittgenstein's Tractatus to RDF or OWL, what a direct mapping looks like, and where it breaks
---

# Is the *Tractatus* an RDF graph?

> **{{ tractatus_link("3.144") }}** {{ tractatus_text("3.144") }}
>
> — **Ludwig Wittgenstein**, [*Tractatus Logico-Philosophicus*](https://tractatus.iolanta.tech/), translated by D. F. Pears & B. F. McGuinness
> {: style="text-align: right" }

This is how we draw [RDF](https://www.w3.org/TR/rdf11-concepts/): names are points, and a triple is [an arrow](https://www.w3.org/TR/rdf11-concepts/#data-model) from one point to another. Turn the arrow around, and it says something else.

It is tempting to go on. {{ tractatus("2.01") }}, and a triple combines a subject & an object. So objects are nodes, relations are edges, facts are assertions, and the world is one big graph.

Has anyone worked this out? And does it hold?

## Who has tried?

I found no detailed mapping of objects, states of affairs & facts to RDF. There are two kinds of work close to it.

### Comparing the ideas

| Author | Comparison |
| --- | --- |
| [Terje Aaberge](https://wab.uib.no/ojs/index.php/agora-alws/article/view/2661/3046) | The closest match. In a paper on the Semantic Web, each atomic sentence stands for an atomic fact, and a conjunction of such sentences is a *picture* of a system. The language is first-order logic; RDF is not mentioned. |
| [Harry Halpin](https://www.ibiblio.org/hhalpin/homepage/thesis/thesis.pdf), 2009, § 6.2.1 | Places the *Tractatus* in the history of theories about what a name, & later a URI, refers to. |
| [Terhi Nurmikko-Fuller](https://www.routledge.com/Linked-Data-for-Digital-Humanities/Nurmikko-Fuller/p/book/9781032055183), 2023, § 1.5.1 | Compares the three parts of a triple with the motto of the book, which says that whatever one knows can be said in three words. I have read only the beginning of this section. |

### Encoding the book

These projects use RDF or [OWL](https://www.w3.org/TR/owl2-overview/) to describe what the book says. They differ in what they turn its concepts & claims into.

| Project | In the graph | Outcome |
| --- | --- | --- |
| [Amélie Zöllner-Weber & Alois Pichler](https://wab.uib.no/ojs/index.php/agora-alws/article/view/2675/3074), 2007 | A concept is a **class**. *Wirklichkeit* (reality) & *Bild* (picture) are at the top, with *Sachverhalt* (state of affairs) under both. | *Tatsache* (fact) belongs under *Sachverhalt*, yet lacks some of its properties. I found the paper but not the ontology. |
| [PhiloSURFical](https://michelepasin.org/projects/philosurfical/index.html) by Michele Pasin & Enrico Motta, 2004–2008 | A concept is an **individual**, linked to the remarks that mention it. An interpretation is an event, so that rival readings can coexist. | The [ontology](http://ontologies.michelepasin.org/rdf/phideas/philosurfical.ttl) & the [data](https://github.com/lambdamusic/wittgensteiniana/blob/main/backups/rdf/wittgensteiniana.ttl) are online. |
| [Wittgenstein ontology](https://wab.uib.no/wab_philospace.page) of the Bergen archives, since 2006 | A **document** or a remark is an individual. | The file defines classes for claims, concepts & perspectives, but I found no instances of them. |
| Jakub Gomułka, [2023](https://wnus.edu.pl/aie/file/article/download/19835.pdf) & [2024](https://ceur-ws.org/Vol-3882/yoda-1.pdf) | A claim is a [**reified** triple](https://www.w3.org/TR/rdf11-mt/#reification): described, but not asserted. | Worked examples for selected remarks. |

Gomułka's verdict on the first of these attempts is that "the Tractarian ontology cannot be directly read as an informational ontology in the sense of OWL".

## Does RDF come from logical atomism?

Bertrand Russell coined the name [logical atomism](https://plato.stanford.edu/entries/logical-atomism/). In [Wittgenstein's version](https://plato.stanford.edu/entries/wittgenstein-atomism/), simple objects combine into states of affairs that do not depend on each other. RDF looks like a child of this view, but I found no sign of direct influence. The [1999 specification](https://www.w3.org/TR/1999/REC-rdf-syntax-19990222/) names its main sources: Web metadata, libraries, structured documents such as XML, and knowledge representation. It describes RDF as "a simple frame system".

There may be a distant common ancestor. RDF later received a [formal semantics](https://www.w3.org/TR/2004/REC-rdf-mt-20040210/) in the tradition of Alfred Tarski. Gert-Jan Lokhorst, who [formalized the *Tractatus*](https://gjclokhorst.nl/wittgenstein.pdf) in 1988, calls the book "primarily a forerunner of Tarski's and Carnap's later contributions to semantics". A forerunner is not necessarily an influence.

RDF and atomism also disagree on what matters most to an atomist. RDF makes small statements & joins them with "and", but its semantics is a model theory, which [tries to be](https://www.w3.org/TR/2004/REC-rdf-mt-20040210/#intro) "metaphysically and ontologically neutral". It does not claim that the world is built from independent facts.

## A direct mapping

This mapping is my own speculation, not an established reading of the book. I also applied it to the whole book, [remark by remark](remarks/index.md). *Plain RDF* below means RDF under [simple entailment](https://www.w3.org/TR/rdf11-mt/#simpleentailment), with no special meaning for any vocabulary.

The step that is easy to miss is that a graph is not the world. It is a picture of the world: {{ tractatus("2.12") }}. Nodes are signs for objects, and a triple says how those objects stand to each other. {{ tractatus("3.21") }}: in `:tom :chases :jerry`, the order of the nodes shows who chases whom. The chasing itself, however, is not shown by the arrangement. It has an IRI of its own; whether that IRI is a name is [another question](#is-a-relation-an-object).

Nor is a triple on the page a proposition yet. What we can see, such as a line of [Turtle](https://www.w3.org/TR/turtle/), is a *propositional sign*. {{ tractatus("3.12", sentence=2) }}. In RDF, an [interpretation](https://www.w3.org/TR/rdf11-mt/#simple-interpretations) supplies that relation: it says what the IRIs refer to. For Wittgenstein, however, this is not one mapping among many, but our thinking: {{ tractatus("3.11", sentence=2) }}. Once interpreted, even a single triple is a picture: {{ tractatus("4.01", sentence=1) }}.

| *Tractatus* | RDF |
| --- | --- |
| Name ({{ tractatus_link("3.203") }}) | [IRI](https://www.w3.org/TR/rdf11-concepts/#section-IRIs) |
| Object | The resource that the IRI denotes |
| Propositional sign ({{ tractatus_link("3.14") }}) | Triple, as written in some syntax |
| Elementary proposition ({{ tractatus_link("4.21") }}) | Asserted triple, under an interpretation |
| State of affairs | What the triple describes, whether or not it is so |
| Positive fact ({{ tractatus_link("2.06") }}) | What makes the triple true: the state of affairs exists |
| Negative fact | What makes the triple false: the state of affairs does not exist |
| Picture ({{ tractatus_link("2.1") }}) | Graph under an interpretation, down to a single triple |
| World | What holds between the resources, in the interpretation that the author of the graph has in mind |

The choice of syntax does not matter here. The same triple in Turtle or [YAML-LD](https://www.w3.org/TR/yaml-ld-10/) differs only in what Wittgenstein calls accidental features, those that come from the way the sign is produced ({{ tractatus_link("3.34") }}). A lone IRI, however, says nothing: {{ tractatus("3.142") }}. RDF agrees, since a graph is [a set of triples](https://www.w3.org/TR/rdf11-concepts/#section-rdf-graph) & has no place for a node on its own.

Wittgenstein goes further: {{ tractatus("3.3") }}. In practice, RDF works like this too. On its own, `:tom` could be a cat, a city or a number. Triples narrow the choice, as does a [document](https://www.w3.org/TR/rdf11-concepts/#referents) from the owner of the IRI. The formal semantics differs: [an interpretation](https://www.w3.org/TR/rdf11-mt/#simple-interpretations) gives every IRI a referent, whether or not a triple uses it.

Nor should we confuse an assertion with the fact that it describes. An assertion can be wrong; the fact is what makes it right.

??? note "More remarks"

    - {{ tractatus_link("1", "1.1", "1.13", "1.2", "2", "2.04", "2.063") }}: the world consists of facts, not of things. A graph is [a set of triples](https://www.w3.org/TR/rdf11-concepts/#section-rdf-graph), not of nodes.
    - {{ tractatus_link("2.0121", "2.0122") }}: a thing cannot stand outside every state of affairs. The nodes of a graph are [the subjects and objects of its triples](https://www.w3.org/TR/rdf11-concepts/#section-triples).
    - {{ tractatus_link("2.0231", "2.0232", "3.221") }}: names do not describe; only propositions do. An IRI [denotes](https://www.w3.org/TR/rdf11-concepts/#resources-and-statements), a triple states.
    - {{ tractatus_link("2.13", "2.131", "2.1511", "2.1512", "2.15121", "2.1514", "2.1515") }}: the elements of a picture stand for objects. An interpretation [maps IRIs to resources](https://www.w3.org/TR/rdf11-mt/#simple-interpretations).
    - {{ tractatus_link("2.1513") }}: the link to reality is part of the picture. An [interpretation](https://www.w3.org/TR/rdf11-mt/#simple-interpretations) is not part of the graph.
    - {{ tractatus_link("2.0272", "2.034", "2.14", "2.141", "2.15", "2.151") }}: what matters in a picture is how its elements are arranged.
    - {{ tractatus_link("2.173", "2.21", "2.22", "2.222", "2.223", "2.224", "4.05", "4.25") }}: a picture can be wrong, and only a comparison with reality can tell. A graph is true or false only [in an interpretation](https://www.w3.org/TR/rdf11-mt/#simple-interpretations).
    - {{ tractatus_link("2.202", "2.203", "4.031", "4.0311") }}: a picture presents a possible situation. In RDF 1.2, a triple [denotes a proposition](https://www.w3.org/TR/rdf12-concepts/#dfn-proposition), and asserting it is a further claim.
    - {{ tractatus_link("3.13") }}: a proposition holds the form of its sense, not the content. A graph contains names, not [the resources they denote](https://www.w3.org/TR/rdf11-concepts/#resources-and-statements).
    - {{ tractatus_link("3.141", "4.032") }}: a proposition is articulate. So is a triple: it has [three parts](https://www.w3.org/TR/rdf11-concepts/#section-triples).
    - {{ tractatus_link("3.1", "3.32") }}: the sign is the part of a proposition that we can perceive. For a triple, this is the text of the [RDF document](https://www.w3.org/TR/rdf11-concepts/#rdf-documents).
    - {{ tractatus_link("3.143", "3.1431") }}: print hides that a proposition is an arrangement. A [drawn graph](https://www.w3.org/TR/rdf11-concepts/#data-model) shows it.
    - {{ tractatus_link("3.2", "3.201", "3.202", "3.22") }}: names are the simple signs that stand for objects.
    - {{ tractatus_link("3.318") }}: a proposition is a function of its expressions. The truth of a triple without blank nodes depends only on what its terms denote, and on [which pairs the property relates](https://www.w3.org/TR/rdf11-mt/#simple-interpretations).
    - {{ tractatus_link("3.33", "3.334") }}: syntax must work without mentioning meaning, and [RDF graphs](https://www.w3.org/TR/rdf11-concepts/#section-rdf-graph) are defined without mentioning it.
    - {{ tractatus_link("3.341", "3.3411", "3.343", "3.344", "4.014", "4.0141") }}: all notations for one sense have something in common, as a score and a record do. For RDF syntaxes, this is [the graph](https://www.w3.org/TR/rdf11-concepts/#rdf-documents).
    - {{ tractatus_link("3.4", "3.41", "3.411", "4.463", "5.5262") }}: a proposition leaves a range open to the facts. A graph leaves open every interpretation that [satisfies](https://www.w3.org/TR/rdf11-mt/#simpleentailment) it.
    - {{ tractatus_link("4.001") }}: the totality of propositions is language. Is RDF the totality of possible graphs?
    - {{ tractatus_link("4.012") }}: *aRb*, "*a* stands in the relation *R* to *b*", strikes us as a picture.
    - {{ tractatus_link("4.02", "4.021", "4.024", "4.027", "4.03") }}: we understand a new proposition from its known parts. We can read a new triple if we know what its IRIs [denote](https://www.w3.org/TR/rdf11-concepts/#referents).
    - {{ tractatus_link("4.022", "4.023", "4.06", "4.061", "4.064") }}: a proposition has a sense before it is true, false or asserted. In RDF 1.2, a [triple term](https://www.w3.org/TR/rdf12-concepts/#section-triple-terms-reification) is not asserted unless it also stands as a triple in the graph.
    - {{ tractatus_link("4.1211") }}: two propositions show that they are about one object. Two triples do this by sharing an IRI, since each occurrence of an IRI [denotes the same resource](https://www.w3.org/TR/rdf11-concepts/#referents).
    - {{ tractatus_link("4.442") }}: no proposition can state that it is itself true. Frege's judgement stroke, "⊢", only shows that the author holds the proposition to be true. RDF has no such sign: a triple is [asserted](https://www.w3.org/TR/rdf12-concepts/#dfn-asserted-triple) by being in the graph. RDF 1.2 even does the opposite of Frege, and marks a triple that is only mentioned, not asserted: [`<<( :tom a :Cat )>>`](https://www.w3.org/TR/rdf12-turtle/#triple-terms). To record who holds a triple to be true, we write other triples about it, such as its provenance in a [nanopublication](https://nanopub.net/guidelines/working_draft/). As Wittgenstein wants, this is not a part of the triple itself.
    - {{ tractatus_link("4.5", "5.47", "5.471", "5.4711") }}: there is one general form of all propositions, compound ones included. RDF has one form for every statement, [the triple](https://www.w3.org/TR/rdf11-concepts/#section-triples), but it matches only elementary propositions.
    - {{ tractatus_link("5.473", "5.4732", "5.4733") }}: every well-formed proposition is legitimate. [Any IRI can be a predicate](https://www.w3.org/TR/rdf11-concepts/#section-triples), even a silly one.
    - {{ tractatus_link("3.02", "3.03", "3.0321", "5.4731") }}: illogical thoughts are impossible, and language itself prevents logical mistakes. RDF prevents much less: a graph may even contain [ill-typed literals](https://www.w3.org/TR/rdf11-mt/#D_interpretations), such as a number that is not one.

## Language disguises thought

{{ tractatus("4.002", sentence=4) }}: from the clothing, we cannot infer the form beneath it. His own example is the word "is" ({{ tractatus_link("3.323") }}). In RDF, one word becomes four different things:

| Sentence | RDF |
| --- | --- |
| Tom *is* a cat. | `:tom a :Cat` |
| Tom *is* grey. | `:tom :colour :grey` |
| The morning star *is* the evening star. | `:morning-star owl:sameAs :evening-star` |
| There *is* a cat. | `[] a :Cat` |

To write the triple, we must decide what we meant. But RDF is clothing too:

```turtle
:tom :chases :jerry .
:Cat rdfs:subClassOf :Animal .
```

Both triples look like *aRb*. The first relates two individuals; the second relates two classes, and means that [whatever is a cat is an animal](https://www.w3.org/TR/rdf-schema/#ch_subclassof). So the form misleads in RDF too. {{ tractatus("4.0031", sentence=2) }}.

Nor is RDF a repair of everyday language: {{ tractatus("5.5563", sentence=1) }}. Language can express every sense, says 4.002. Plain RDF cannot: it can [only join statements with "and"](https://www.w3.org/TR/rdf11-mt/#shared-blank-nodes-informative) & say that [something exists](https://www.w3.org/TR/rdf11-mt/#blank-nodes). RDFS adds a little of "all".

??? note "More remarks"

    - {{ tractatus_link("3.322", "3.324", "3.325") }}: a good notation does not use one sign for two symbols. IRIs [have global scope](https://www.w3.org/TR/rdf11-concepts/#referents), and using one IRI for two things is an error, a *collision*. Yet one IRI may serve both as a predicate and as a node.
    - {{ tractatus_link("3.262", "3.326", "3.327", "3.328") }}: the use of a sign shows its meaning. For an IRI, [its owner](https://www.w3.org/TR/rdf11-concepts/#referents) decides, but only by convention.
    - {{ tractatus_link("3.263", "4.026") }}: primitive signs need elucidations. Vocabularies have [`rdfs:comment`](https://www.w3.org/TR/rdf-schema/#ch_comment), a description for humans.
    - {{ tractatus_link("3.342", "3.3421") }}: notations are partly arbitrary, but what they make possible is not.
    - {{ tractatus_link("4.011", "4.016") }}: a printed sentence does not look like a picture, but it is one.
    - {{ tractatus_link("4.025") }}: we translate the parts, not the whole. Vocabularies are also aligned term by term, for example with the [mapping properties](https://www.w3.org/TR/skos-reference/#mapping) of SKOS.
    - {{ tractatus_link("4.112", "4.115", "4.116") }}: philosophy makes thoughts clear. Is this what modelling does?
    - {{ tractatus_link("4.1213") }}: a sign-language in which everything is right already gives us the right point of view.
    - {{ tractatus_link("5.4541", "5.47321") }}: simplicity, and no unnecessary signs.
    - {{ tractatus_link("5.6", "5.61") }}: the limits of my language. What a graph cannot name, it can only say to [exist](https://www.w3.org/TR/rdf11-mt/#blank-nodes).
    - {{ tractatus_link("6.341", "6.342") }}: a net laid over the world gives the description its form. So does a [vocabulary](https://www.w3.org/TR/rdf11-concepts/#vocabularies), and another net is always possible. That a net fits says nothing about the world; how finely and how simply it fits does. But his net can be made as fine as we wish, while a vocabulary with no word for colour cannot describe colour, however many triples we write.
    - {{ tractatus_link("6.3431", "6.3432", "6.35") }}: some laws are only about the net, but the laws of physics still speak about objects: never about particular ones, always about any. The axioms of an ontology are often like that: `:Cat rdfs:subClassOf :Animal` names no cat, and [speaks of every cat](https://www.w3.org/TR/rdf-schema/#ch_subclassof). In RDF, though, it is one more triple, next to those about Tom.

## Where it breaks

### States of affairs are independent

{{ tractatus("2.061") }}, and {{ tractatus("5.134") }}. Triples can be [deduced from other triples](https://www.w3.org/TR/rdf11-mt/#rdfs_patterns):

```turtle
:Cat rdfs:subClassOf :Animal .
:tom a :Cat .

# With RDFS, it follows that:
:tom a :Animal .
```

By Wittgenstein's test, the three statements cannot all be elementary. The mapping therefore holds only for triples that neither entail nor contradict each other, under the [entailment regime](https://www.w3.org/TR/rdf11-mt/#semantic-extensions-and-entailment-regimes) in use. Under RDFS or OWL, few real graphs consist of those.

A state of affairs cannot be a larger subgraph either, because subgraphs overlap: a graph [entails all its subgraphs](https://www.w3.org/TR/rdf11-mt/#properties-of-simple-entailment-informative).

??? note "More remarks"

    - {{ tractatus_link("1.21", "2.062", "4.211") }}: more on independence.
    - {{ tractatus_link("4.27", "4.28", "4.3") }}: *n* states of affairs allow 2ⁿ combinations. In plain RDF, this also holds for *n* triples of IRIs, because the only such triples that a graph entails are [its own](https://www.w3.org/TR/rdf11-mt/#properties-of-simple-entailment-informative).
    - {{ tractatus_link("5.11", "5.12", "5.121", "5.122", "5.124", "5.1241", "5.14") }}: what it means to follow from something. [Entailment](https://www.w3.org/TR/rdf11-mt/#simpleentailment) in RDF is defined in much the same way: whatever satisfies the one satisfies the other.
    - {{ tractatus_link("5.123") }}: a god who makes some propositions true also makes true all that follows from them, and creates their objects. Read "world" as "[interpretation](https://www.w3.org/TR/rdf11-mt/#simple-interpretations)", and both halves hold in RDF. An interpretation that satisfies a graph satisfies everything that the graph entails. The subject and object of every true triple denote something in its universe.
    - {{ tractatus_link("5.13", "5.131", "5.132", "6.122", "6.1221") }}: we see what follows from the propositions alone, so laws of inference are superfluous. RDFS has [entailment patterns](https://www.w3.org/TR/rdf11-mt/#rdfs_patterns), but they are informative: what follows is fixed by the interpretations.
    - {{ tractatus_link("5.141") }}: propositions that follow from each other are one proposition. [Equivalent graphs](https://www.w3.org/TR/rdf11-concepts/#entailment) can still be different graphs, for example when one has [redundant](https://www.w3.org/TR/rdf11-mt/#dfn-lean) triples.
    - {{ tractatus_link("4.46", "4.461", "4.462", "4.464", "4.465", "4.4661", "5.142", "5.143", "6.1", "6.11") }}: tautologies say nothing and follow from everything. So does the [empty graph](https://www.w3.org/TR/rdf11-mt/#properties-of-simple-entailment-informative). Plain RDF has no contradictions: every graph [is satisfiable](https://www.w3.org/TR/rdf11-mt/#properties-of-simple-entailment-informative).
    - {{ tractatus_link("2.225", "3.04", "3.05", "6.113") }}: no picture is true in advance. The [axiomatic triples](https://www.w3.org/TR/rdf11-mt/#RDF_axiomatic_triples) of RDF are, in every RDF interpretation.
    - {{ tractatus_link("5.15", "5.151", "5.152") }}: one proposition gives another a probability: the share of the cases where the first is true in which the second is true too. Entailment is the limiting case, with probability 1. RDF [defines](https://www.w3.org/TR/rdf11-mt/#simpleentailment) only this case. For independent triples, we can count the rest ourselves: a graph gives ½ to one triple that it does not contain, ¼ to two, and so on.
    - {{ tractatus_link("5.133", "5.135", "5.136", "5.1361", "6.37") }}: inference is logical, never causal. In plain RDF, `:Rain :causes :WetStreet` does not let us infer a wet street from rain, whatever the predicate is called: a graph entails only those triples without blank nodes that [it contains](https://www.w3.org/TR/rdf11-mt/#properties-of-simple-entailment-informative). A rule can add the inference, but then the rule is one more premise.
    - {{ tractatus_link("6.3751") }}: a point cannot have two colours. Plain RDF [cannot forbid it](https://www.w3.org/TR/rdf11-mt/#properties-of-simple-entailment-informative); OWL can, with [disjoint classes](https://www.w3.org/TR/owl2-syntax/#Disjoint_Classes).

### Pictures show what is not the case

{{ tractatus("2.11") }}. A plain RDF graph can present only existence. OWL adds [negative property assertions](https://www.w3.org/TR/owl2-syntax/#Negative_Object_Property_Assertions), which deny one statement each.

The *Tractatus* needs no such list. {{ tractatus("1.12") }}, provided that these are *all* the facts ({{ tractatus_link("1.11") }}). This resembles a closed world: what is not stated is false. RDF works the other way: some [interpretations](https://www.w3.org/TR/rdf11-mt/#simpleentailment) that satisfy a graph make a missing triple true, others make it false, & so the triple is merely unknown. OWL calls this [open-world semantics](https://www.w3.org/TR/owl2-syntax/#Complement_of_Class_Expressions).

The two do not contradict each other. Wittgenstein speaks about the world, which is complete; a graph is somebody's partial knowledge of it. I found nobody who draws this comparison.

??? note "More remarks"

    - {{ tractatus_link("2.05", "2.06", "2.201", "4.063", "4.1", "4.2") }}: reality includes what does not exist.
    - {{ tractatus_link("3.01", "4.11", "4.26") }}: all true propositions together describe the world completely. A graph cannot say that it is complete, because adding triples never [cancels an entailment](https://www.w3.org/TR/rdf11-mt/#dfn-monotonic).
    - {{ tractatus_link("5.524", "5.5561") }}: with the objects, *all* objects are given. In OWL, a class can have more members than we name, unless an axiom closes it, for example with [an enumeration](https://www.w3.org/TR/owl2-syntax/#Enumeration_of_Individuals).
    - {{ tractatus_link("3.42", "4.0641", "5.44", "5.5151") }}: a proposition already brings its negation with it. A triple can be false too, but plain RDF has no sign to say so: [every graph](https://www.w3.org/TR/rdf11-mt/#properties-of-simple-entailment-informative) is satisfiable. OWL needs a separate kind of statement, the [negative assertion](https://www.w3.org/TR/owl2-syntax/#Negative_Object_Property_Assertions).
    - {{ tractatus_link("4.062", "4.0621", "5.512") }}: nothing in reality corresponds to "not". OWL has [`owl:complementOf`](https://www.w3.org/TR/owl2-syntax/#Complement_of_Class_Expressions), but it negates classes, not statements.
    - {{ tractatus_link("4.0312", "4.441", "5.4", "5.42", "5.441", "5.461", "5.4611") }}: logical constants do not stand for anything. RDF has no sign for "and": [the graph itself](https://www.w3.org/TR/rdf11-mt/#shared-blank-nodes-informative) is a conjunction. OWL has [`owl:intersectionOf`](https://www.w3.org/TR/owl2-syntax/#Intersection_of_Class_Expressions), but for classes.
    - {{ tractatus_link("4.4", "4.41", "4.411", "4.51", "4.52", "5", "5.01", "5.3", "5.41") }}: every proposition is a truth-function of elementary ones. A graph without blank nodes is only a conjunction of its triples.
    - {{ tractatus_link("4.44", "4.442", "5.101") }}: a truth table is itself a propositional sign, and two propositions have 16 of them. With two triples *p* and *q*, [plain RDF](https://www.w3.org/TR/rdf11-mt/#simple-interpretations) can express four: both, (TFFF); only *p*, (TFTF); only *q*, (TTFF); and the empty graph, (TTTT), which is the tautology. The other 12, such as "not *p*" and "*p* or *q*", need more than plain RDF. A graph can store any of the 16 tables as data, but then it describes the sign and does not assert the proposition.
    - {{ tractatus_link("4.023") }}: a proposition leaves reality only two answers, yes or no. In one [interpretation](https://www.w3.org/TR/rdf11-mt/#simple-interpretations), a triple without blank nodes is also either true or false. "Unknown" is not a third truth value: it means that the graph allows interpretations of both kinds.
    - {{ tractatus_link("4.431", "4.441") }}: Frege was wrong to treat "the true" and "the false" as objects. RDF Semantics agrees about triples: a name [refers to a resource](https://www.w3.org/TR/rdf11-mt/#simple-interpretations), but a triple is only true or false. A literal is different: [`xsd:boolean`](https://www.w3.org/TR/xmlschema11-2/#boolean) has the values true and false, so `true` refers to a truth value.
    - {{ tractatus_link("4.063") }}: "is true" is not the verb of a proposition. To assert a triple, we do not add "is true" either. A triple such as `:proposition :isTrue true` would make truth a property of a thing.
    - {{ tractatus_link("5.5", "5.502", "5.51", "6", "6.001") }}: one operation, joint negation, builds everything. RDF Semantics combines graphs only by [union and merge](https://www.w3.org/TR/rdf11-mt/#shared-blank-nodes-unions-and-merges).

### Situations have no names

RDF does what 3.144 rules out, or comes close to it. [Reification](https://www.w3.org/TR/rdf11-mt/#reification) gives a node to a statement, or rather to one written copy of it, and does not state the triple itself. [Triple terms](https://www.w3.org/TR/rdf12-concepts/#section-triple-terms), in the draft of RDF 1.2, put a triple in the place of an object. In both cases, an arrow is treated as a point. A [named graph](https://www.w3.org/TR/rdf11-concepts/#section-dataset) does less: it pairs a graph with a name, but that name does not have to denote the graph.

One defence is that these devices name what was *said*, not the situation itself. We need that to record who said it, or when.

??? note "More remarks"

    - {{ tractatus_link("3.332") }}: no proposition can speak about itself. A triple can come close: its subject can be the IRI of the document that contains it.
    - {{ tractatus_link("3.24") }}: a complex is given by a description, which can be wrong. An IRI [refers to something](https://www.w3.org/TR/rdf11-mt/#simple-interpretations) in every interpretation.
    - {{ tractatus_link("5.1511", "5.153", "5.155", "5.156") }}: by itself, a proposition is neither probable nor improbable. A confidence of 0.5 on a [reified](https://www.w3.org/TR/rdf12-concepts/#section-triple-terms-reification) triple does not say what gives it that probability. A closer model would name three things: the evidence, the proposition, and the ratio between them.
    - {{ tractatus_link("5.54", "5.541", "5.542") }}: "A believes that p" does not relate A to a proposition. RDF 1.2 allows what he rejects: a [reifier](https://www.w3.org/TR/rdf12-concepts/#section-triple-terms-reification) can be a belief, linked to the triple term that denotes the proposition.

### Objects are simple

An object has no parts ({{ tractatus_link("2.02", "2.021") }}). An RDF resource can be [anything](https://www.w3.org/TR/rdf11-concepts/#resources-and-statements): a person, a city, a number. A person or a city has parts, so its IRI is a name in Wittgenstein's sense only if we treat them as simple. RDF Semantics does: a resource is just [a member of a set](https://www.w3.org/TR/rdf11-mt/#simple-interpretations).

??? note "More remarks"

    - {{ tractatus_link("2.0201", "3.23", "3.25", "3.251", "3.3442", "4.221") }}: analysis ends in simple parts, and in only one way. RDF modelling ends where the author stops.
    - {{ tractatus_link("4.2211") }}: even an infinitely complex world consists of objects and states of affairs. Does that make it expressible in RDF? Its size is no obstacle, because RDF graphs [can be infinite](https://www.w3.org/TR/rdf11-mt/#properties-of-simple-entailment-informative). The shape is: a triple joins two nodes, so a state of affairs with infinitely many objects needs [an extra node](https://www.w3.org/TR/swbp-n-aryRelations/#pattern1) and infinitely many triples. These triples are no longer independent facts. Names are a limit too: an IRI is a finite string, so there are only countably many.
    - {{ tractatus_link("2.011", "2.012", "2.0123", "2.0124", "2.013", "2.014", "2.0141", "2.033") }}: an object contains all its possible combinations. [Any IRI](https://www.w3.org/TR/rdf11-concepts/#section-triples) combines with any other.
    - {{ tractatus_link("2.0131") }}: a speck must have some colour. In RDF, no property is obligatory; SHACL can require one, with [`sh:minCount`](https://www.w3.org/TR/shacl/#MinCountConstraintComponent).
    - {{ tractatus_link("2.0211", "2.0212") }}: without substance, sense would depend on truth. Do triples make sense without it?
    - {{ tractatus_link("2.022", "2.023", "2.024", "2.025", "2.026", "2.027", "2.0271") }}: objects are the same in every possible world. Each RDF interpretation has [its own universe](https://www.w3.org/TR/rdf11-mt/#simple-interpretations).
    - {{ tractatus_link("3.26", "3.261") }}: names cannot be defined, only used. RDF does not look inside an IRI either: it compares IRIs [as whole strings](https://www.w3.org/TR/rdf11-concepts/#section-IRIs).

### Is a relation an object?

In RDF, a predicate is named by an IRI, and that IRI [can also be a node](https://www.w3.org/TR/rdf11-concepts/#section-triples). In {{ tractatus_link("3.1432") }}, what says that *a* stands in a relation to *b* is the fact that the signs "a" & "b" are themselves related. On that reading, a predicate is an arrangement & not a name.

A predicate is certainly an *expression*: {{ tractatus("3.31", sentence=1) }}. But so are the nodes. What sets the predicate apart is its form, two places to fill:

```turtle
:tom :chases :jerry .
:chases rdfs:label "chases" .
```

The first `:chases` has these two places; the second is just a node. Wittgenstein would see one sign & two symbols, since a symbol is a sign together with the way it is used ({{ tractatus_link("3.321") }}). RDF sees one IRI with one referent.

Readers disagree on whether a relation is an object. Lokhorst relies on Wittgenstein's notebooks to count relations among the objects.

??? note "More remarks"

    - {{ tractatus_link("2.03", "2.031", "2.032") }}: objects hold together like links of a chain, without anything between them. In a triple, [the predicate](https://www.w3.org/TR/rdf11-concepts/#data-model) is between them.
    - {{ tractatus_link("2.16", "2.161", "2.17", "2.171", "2.18", "2.181", "2.182", "2.19", "2.2") }}: a picture shares its form with what it depicts. What does a triple share?
    - {{ tractatus_link("4.04") }}: a proposition has as many parts as the situation. RDF can express a relation between three things [only indirectly](https://www.w3.org/TR/rdf11-concepts/#resources-and-statements), for example with [an extra node](https://www.w3.org/TR/swbp-n-aryRelations/#pattern1).
    - {{ tractatus_link("4.22", "4.23", "4.24") }}: an elementary proposition consists of names in combination.
    - {{ tractatus_link("2.01231", "4.123", "4.125", "4.1251") }}: internal properties and relations are those without which we cannot think of the object. RDF does not mark the difference.
    - {{ tractatus_link("5.55", "5.553", "5.554", "5.5541", "5.5542", "5.556") }}: we cannot say in advance what forms elementary propositions have, not even whether we will need a sign for a 27-place relation. RDF says: a property is always [a binary relation](https://www.w3.org/TR/rdf11-concepts/#resources-and-statements).
    - {{ tractatus_link("5.557") }}: the application of logic decides which elementary propositions there are. RDF also leaves the choice of a [vocabulary](https://www.w3.org/TR/rdf11-concepts/#vocabularies) to its users.
    - {{ tractatus_link("3.333", "5.251") }}: a function cannot be its own argument. An RDF property [can](https://www.w3.org/TR/rdf11-mt/#simple-interpretations).

### Identity is not a relation

{{ tractatus("5.53", sentence=1) }}. One object, one name; two names, two objects. In RDF, many IRIs can refer to one thing, since there is no [unique name assumption](https://www.w3.org/TR/owl2-syntax/#Maximum_Cardinality), and OWL has a predicate to say so:

```turtle
:morning-star owl:sameAs :evening-star .
```

This looks like any other relation between two things, but Wittgenstein disagrees: {{ tractatus("5.5301", sentence=1) }}. At best, `a = b` is a rule about signs: one can be substituted for the other ({{ tractatus_link("4.241") }}). OWL describes [`owl:sameAs`](https://www.w3.org/TR/owl2-syntax/#Individual_Equality) in both ways: the individuals are equal, and each name is a synonym for the other.

But did we not *discover* that the two stars are one? His answer could be that we discovered something else: one thing fits two descriptions. OWL can work like this too. If Peter has at most one daughter, and both `:meg` & `:megan` are his daughter, then `:meg owl:sameAs :megan` [follows](https://www.w3.org/TR/owl2-syntax/#Maximum_Cardinality). The discovery is in the premises.

[`owl:equivalentClass`](https://www.w3.org/TR/owl-ref/#equivalentClass-def) is a different case. It can say that two classes have the same members, such as the US President & the principal resident of the White House. That is a claim about the world, not an identity. Used as a definition, however, it is again a rule about signs.

??? note "More remarks"

    - {{ tractatus_link("2.0233", "2.02331", "5.5302") }}: can two things share all their properties? In OWL they can: two resources can be stated to be [different](https://www.w3.org/TR/owl2-syntax/#Individual_Inequality), and still have all their other properties in common.
    - {{ tractatus_link("4.241") }}: a definition is a rule about signs. The closest match is not a triple, but [a prefix in Turtle](https://www.w3.org/TR/turtle/#prefixed-name): it makes a short sign stand for an IRI, and leaves no trace in the graph.
    - {{ tractatus_link("4.242", "4.243", "6.2322") }}: identity of meaning cannot be asserted. If we understand two names, we already know. An `owl:sameAs` triple is an assertion: it can follow from other triples, and it can contradict one that says the two are [different](https://www.w3.org/TR/owl2-syntax/#Individual_Inequality).
    - {{ tractatus_link("5.5303") }}: to say that two things are identical is nonsense. To say it of one thing says nothing.
    - {{ tractatus_link("5.532") }}: two variables stand for two things, so (∃x,y).f(x,y) needs two. For Russell they can be one thing, and RDF sides with Russell: two [blank nodes](https://www.w3.org/TR/rdf11-mt/#blank-nodes) can stand for the same thing.
    - {{ tractatus_link("5.531", "5.533", "5.534", "5.535") }}: how to do without the sign. This needs a [unique name assumption](https://www.w3.org/TR/owl2-syntax/#Individual_Inequality), which OWL can only state name by name.
    - {{ tractatus_link("5.5321") }}: "only one" without identity. OWL has [cardinality restrictions](https://www.w3.org/TR/owl2-syntax/#Exact_Cardinality).
    - {{ tractatus_link("6.2", "6.232") }}: an equation is a pseudo-proposition, because the two expressions themselves show that they mean the same. RDF literals come close: `"1"^^xsd:integer` and `"01"^^xsd:integer` [have the same value](https://www.w3.org/TR/rdf11-concepts/#section-Graph-Literal). The datatype decides this, and no triple has to state it.
    - {{ tractatus_link("6.23", "6.2323", "6.24") }}: equations show that two expressions can be substituted. The [rules of OWL 2 RL](https://www.w3.org/TR/owl2-profiles/#eq-rep-s) use `owl:sameAs` like this.

### Form shows itself

{{ tractatus("4.1212") }}. For Wittgenstein, a language cannot describe the form that it shares with the world. RDF describes itself in RDF: it has terms for triples, such as [`rdf:subject`](https://www.w3.org/TR/rdf-schema/#ch_subject), & RDFS even has a class of everything, [`rdfs:Resource`](https://www.w3.org/TR/rdf-schema/#ch_resource).

??? note "More remarks"

    - {{ tractatus_link("2.172", "2.174", "4.041", "4.12", "4.121") }}: a picture cannot depict its own form.
    - {{ tractatus_link("4.122", "4.124", "4.1241") }}: formal properties show themselves, and cannot be stated.
    - {{ tractatus_link("3.331", "6.123") }}: Russell's theory of types is wrong, and a law of logic does not apply to itself. In RDFS, `rdfs:Class` is [an instance of itself](https://www.w3.org/TR/rdf-schema/#ch_class).
    - {{ tractatus_link("4.128") }}: logic has no pre-eminent numbers, so there is no philosophical monism or dualism. RDFS has one [class of everything](https://www.w3.org/TR/rdf-schema/#ch_resource). That something belongs to it is [true in every RDFS interpretation](https://www.w3.org/TR/rdf11-mt/#rdfs-interpretations), so it says nothing, like a tautology. But for Wittgenstein a tautology is not nonsensical ({{ tractatus_link("4.4611") }}), and "a is an object" is ({{ tractatus_link("4.1272") }}). An ontology with two disjoint top classes chooses dualism in the same way.
    - {{ tractatus_link("5.452") }}: Russell and Whitehead state some primitive propositions in words, outside their own symbolism, and he calls this illicit. RDFS does the same. It states a part of its meaning in [triples](https://www.w3.org/TR/rdf11-mt/#RDFS_axiomatic_triples), but what `rdfs:subClassOf` lets us infer is defined in [the text of the specification](https://www.w3.org/TR/rdf11-mt/#rdfs-interpretations). We can write such rules as data, in [Notation3](https://w3c-cg.github.io/N3/spec/#n3rules) or even in plain triples, with [SHACL rules](https://www.w3.org/TR/shacl-af/#rules). But then the meaning of `=>` or `sh:rule` is defined in words, and an engine must already know it. Lewis Carroll's [Tortoise](https://en.wikipedia.org/wiki/What_the_Tortoise_Said_to_Achilles) plays the same trick on Achilles: each rule that he writes down needs another one. Simple entailment is closer to his ideal ({{ tractatus_link("5.132") }}). Without blank nodes, we only [compare the triples](https://www.w3.org/TR/rdf11-mt/#properties-of-simple-entailment-informative).
    - {{ tractatus_link("5.454") }}: logic has no classification, and no distinction between the general and the specific. Ontologies are often split along that line: a T-Box about concepts, and an A-Box about individuals. The split is only a custom: "from the point of view of logic, there is [no principal difference](https://arxiv.org/abs/1201.4089)". In RDF, both are triples. A T-Box that classifies cats describes the world, so the remark does not forbid it. But RDFS makes [classes](https://www.w3.org/TR/rdf-schema/#ch_classes) a part of its own vocabulary.
    - {{ tractatus_link("6.12", "6.124", "6.13") }}: logic shows the scaffolding of the world, and has no subject matter of its own.
    - {{ tractatus_link("6.54") }}: by its own account, the book consists of nonsensical propositions. Then a graph that encodes the book does not picture anything either.
    - {{ tractatus_link("6.522", "7") }}: what cannot be said shows itself. What does a graph show, but not say?

### Variables

For Wittgenstein, a proposition with a gap is a variable. Its values are all the propositions that we get by filling the gap. The closest match is a SPARQL [triple pattern](https://www.w3.org/TR/sparql11-query/#sparqlTriplePatterns). RDF Semantics does compare blank nodes to [variables](https://www.w3.org/TR/rdf11-mt/#shared-blank-nodes-informative), but existential ones: a triple with a blank node is not a gap to fill, but a claim that [something exists](https://www.w3.org/TR/rdf11-mt/#blank-nodes).

??? note "More remarks"

    - {{ tractatus_link("3.311", "3.312", "3.313", "3.314") }}: an expression, presented by a variable whose values are propositions.
    - {{ tractatus_link("3.315") }}: with every sign turned into a variable, only a logical form is left. In SPARQL, this is [`?s ?p ?o`](https://www.w3.org/TR/sparql11-query/#sparqlTriplePatterns).
    - {{ tractatus_link("3.316", "3.317", "5.501") }}: how the values are given: as a list, by a function or by a law. SPARQL has [`VALUES`](https://www.w3.org/TR/sparql11-query/#inline-data), [triple patterns](https://www.w3.org/TR/sparql11-query/#sparqlTriplePatterns) and [property paths](https://www.w3.org/TR/sparql11-query/#propertypaths).
    - {{ tractatus_link("4.1252", "4.1273") }}: a successor, a successor of a successor, and so on: this is a series of forms. SPARQL has [paths of arbitrary length](https://www.w3.org/TR/sparql11-query/#propertypath-arbitrary-length), but a path only looks for connections in a given graph. It does not define a form.
    - {{ tractatus_link("5.501", "6.03") }}: a formal law can produce the values of a variable one after another, as [0, ξ, ξ+1] produces the integers. A triple pattern finds only the values that are in the graph.
    - {{ tractatus_link("5.526", "5.5261") }}: the world can be described without names, by general propositions only. A graph of [blank nodes](https://www.w3.org/TR/rdf11-mt/#blank-nodes) comes close, but its predicates [must be IRIs](https://www.w3.org/TR/rdf11-concepts/#section-triples).
    - {{ tractatus_link("5.52", "5.521") }}: "some" and "all" are connected by negation. Plain RDF can say "some", with a [blank node](https://www.w3.org/TR/rdf11-mt/#blank-nodes): `[] a :Cat`. It has no negation, so it cannot get from there to "all". RDFS says "all" with a word of its own: `:Cat rdfs:subClassOf :Animal` means that [all cats are animals](https://www.w3.org/TR/rdf-schema/#ch_subclassof).
    - {{ tractatus_link("4.0411", "5.522", "5.523") }}: what a sign for generality must show, including its scope. RDF [has no quantifier signs](https://www.w3.org/TR/rdf11-mt/#shared-blank-nodes-informative); a blank node is quantified over its whole graph.

### Formal concepts are not classes

"Number", "object" and "fact" are formal concepts. When something falls under one, we cannot say it. {{ tractatus("4.126", 3) }}. So "1 is a number" is nonsensical, and a formal concept is expressed by a variable, not by a class ({{ tractatus_link("4.1272") }}).

An RDF literal follows this rule. Its [datatype is a part of the sign](https://www.w3.org/TR/rdf11-concepts/#section-Graph-Literal), so the sign itself shows that it stands for an integer. RDF does not let us say it as well, because a literal [cannot be a subject](https://www.w3.org/TR/rdf11-concepts/#section-triples):

| "1 is a number" | Turtle | Legal in RDF? |
| --- | --- | --- |
| Shown | `"1"^^xsd:integer` | Yes, as a literal |
| Said | `"1"^^xsd:integer a xsd:integer` | No |

But RDF does not keep to the rule. [All datatypes are classes](https://www.w3.org/TR/rdf-schema/#ch_classes), so `[] a xsd:integer`, "there is a number", is legal. The sign can also mislead: `"abc"^^xsd:integer` is [legal, but has no value](https://www.w3.org/TR/rdf11-concepts/#section-Graph-Literal).

For the variable, the closest match is `?n` in SPARQL, with a filter on its [datatype](https://www.w3.org/TR/sparql11-query/#func-datatype): `FILTER(datatype(?n) = xsd:integer)`. For Wittgenstein too, the values of a variable are stipulated ({{ tractatus_link("3.316") }}), and the stipulation describes only signs, not what they signify ({{ tractatus_link("3.317") }}). The filter does the same: it tests the literal itself. The pattern `?n a ex:Number` does not: its matches depend on which triples the graph contains, so `ex:Number` is an ordinary concept.

??? note "More remarks"

    - {{ tractatus_link("4.127", "4.1271", "4.53") }}: every variable is the sign of a formal concept, and so is the general form of a proposition.
    - {{ tractatus_link("3.327", "4.24") }}: a sign has a logical form only together with its use. In *fx*, the place of *x* shows that it stands for a name. In a triple pattern, the place also limits what can replace a variable: a predicate [can only be an IRI](https://www.w3.org/TR/rdf11-concepts/#section-triples).
    - {{ tractatus_link("4.1272") }}: object, complex, fact, function and number are different formal concepts. RDF has only [three kinds of terms](https://www.w3.org/TR/rdf11-concepts/#section-triples): IRIs, literals and blank nodes. An IRI can stand for any of the five.
    - {{ tractatus_link("4.1274", "5.5351") }}: nobody can ask whether a formal concept exists, or state that something is a proposition. In RDFS, [`rdfs:Resource`](https://www.w3.org/TR/rdf-schema/#ch_resource) and [`rdf:Statement`](https://www.w3.org/TR/rdf-schema/#ch_statement) are classes like any other. A graph that sorts things into objects and facts with `rdf:type` describes the book from outside.
    - {{ tractatus_link("4.12721") }}: a formal concept is given with its instances, so it cannot be introduced next to them.

## So, is it?

No, but an interpreted RDF graph is a fair candidate for a Tractarian picture: names, combined in a definite way, that say how things stand.

It is still a different kind of picture. Its triples can depend on each other, its names can stand for complex things, & it talks about relations, identity & its own form as if they were things. Plain RDF also has no way to say "no", or "that is all".

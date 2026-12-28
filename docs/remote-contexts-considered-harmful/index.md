---
title: "Remote contexts considered harmful"
description: Remote JSON-LD contexts make document meaning depend on mutable network resources
date: "2026-04-19"
hide: [toc]
---

# Remote `@context`s considered harmful <small>April 19, 2026</small>

## Problem

A JSON-LD document with a remote context does not fully define its own meaning. Its semantics depend on bytes fetched later from another URL.

The front page of [:material-web: `json-ld.org`](https://json-ld.org/) presents us with an example statement about John Lennon, a famous British rock musician. For the sake of brevity and readability, let's rewrite this example in [YAML-LD](https://www.w3.org/TR/yaml-ld-10/) and render it as a graph.

<div class="grid" markdown>
<div markdown>
```yaml
--8<-- "docs/remote-contexts-considered-harmful/john-lennon.yamlld"
```
</div>
<div markdown>
```mermaid
--8<-- "docs/remote-contexts-considered-harmful/john-lennon.mmd"
```
</div>
</div>

The machine responsible for rendering the graph was able to discern that the `born:` property maps to machine-readable [`http://schema.org/birthDate`](http://schema.org/birthDate). That was possible thanks to the remote context that we referenced from [https://json-ld.org/contexts/person.jsonld](https://json-ld.org/contexts/person.jsonld), here is the relevant excerpt:


```json title="person.jsonld"
…
--8<-- "docs/remote-contexts-considered-harmful/person.jsonld:19:23"
…
```

## What could go wrong?

What if the **same** context URL — `https://json-ld.org/contexts/person.jsonld` — returns **different** JSON than authors and readers expect? Nothing in *your* repository needs to change; only the bytes served at that URL change.

For instance, [json-ld.org](https://json-ld.org) has been hacked, and now it returns a hostile response which keeps the same keys yet remaps `born` → `schema:deathDate` and `spouse` → `schema:parent`.

This would alter the meaning of the document about John Lennon:

<div class="grid" markdown>
<div markdown>
```json title="Spoofed person.jsonld (excerpt)"
…
--8<-- "docs/remote-contexts-considered-harmful/person-spoofed.jsonld:16:19"
…
--8<-- "docs/remote-contexts-considered-harmful/person-spoofed.jsonld:59:62"
…
```
</div>
<div markdown>
```mermaid
--8<-- "docs/remote-contexts-considered-harmful/john-lennon-spoofed.mmd"
```
</div>
</div>

[JSON-LD 1.1 specification § Security Considerations](https://www.w3.org/TR/json-ld11/#security) warns:

> JSON-LD contexts that are loaded from the Web over non-secure connections, such as
> HTTP, run the risk of being altered by an attacker such that they may modify the
> JSON-LD active context in a way that could compromise security.

## Risks

An attack is only one of the ways to get there.

- **The context changes.** Nobody has to be malicious. A maintainer can revise a term, publish an incompatible version at the same URL, or make a mistake. Old documents keep pointing at that URL and now mean something else.
- **The context is spoofed.** The URL answers, but with an attacker's content, after [DNS cache poisoning](https://www.first.org/global/sigs/dns/stakeholder-advice/cache-poisoning), [domain hijacking](https://www.icann.org/en/icann-acronyms-and-terms/domain-name-registration-hijacking-en), or a [subdomain takeover](https://owasp.org/www-project-web-security-testing-guide/latest/4-Web_Application_Security_Testing/02-Configuration_and_Deployment_Management_Testing/10-Test_for_Subdomain_Takeover). Attacker-controlled contexts have already led to a [vulnerability in Mastodon](https://github.com/mastodon/mastodon/security/advisories/GHSA-3fjr-858r-92rw).
- **The context cannot be reached.** The server may be gone, or the client may be offline on purpose. Without the context, the terms it defines cannot be expanded.
- **The request reveals something.** Each fetch tells the publisher of the context that somebody is processing a document, and when.
- **The server is overloaded.** Millions of documents can share one context URL, and every processor may ask for it.

## What `@protected` can do

JSON-LD 1.1 has one defence built in: a context can mark its terms as [`@protected`](https://www.w3.org/TR/json-ld11/#protected-term-definitions), so that later contexts cannot redefine them. Here `born` and `spouse` are protected before the spoofed context is loaded, and the processor rejects the document:

<div class="grid" markdown>
<div markdown>
```yaml title="john-lennon-protected.yamlld"
--8<-- "docs/remote-contexts-considered-harmful/john-lennon-protected.yamlld"
```
</div>
<div markdown>
```text title="Result"
--8<-- "docs/remote-contexts-considered-harmful/john-lennon-protected-result.txt:1:5"
…
```
</div>
</div>

This helps less than it seems to:

- The terms have to be defined inline first, which removes much of the reason to load them remotely.
- Only those terms are protected. A term resolved through `@vocab` is not.
- A property-scoped context can still override a protected term.
- Nothing checks the remote context itself.

## Where this went

This note used to compare eight remedies. The [JSON-LD Working Group](https://www.w3.org/groups/wg/json-ld/) has since taken up the subject, and I work on it there. As of December 28, 2026:

**Already in the draft of [JSON-LD Best Practices](https://w3c.github.io/json-ld-bp/)**

- [Use vetted contexts](https://w3c.github.io/json-ld-bp/#vetted-contexts): resolve only approved contexts, from local copies. In Python, PyLD has [`FrozenDocumentLoader`](https://digitalbazaar.github.io/pyld/reference/document-loaders/frozen/) for this.
- [Cache contexts](https://w3c.github.io/json-ld-bp/#cache-context), and keep the cache when the process restarts.

**Under discussion**

- [When to put the context inline](https://github.com/w3c/json-ld-bp/pull/102), and when to refer to a shared one or to your own.
- How a document can say which context it expects, by its hash: in [an `@sri` keyword](https://github.com/w3c/json-ld-bp/issues/80), in the [`#fragment`](https://github.com/w3c/json-ld-bp/issues/82) or the [`?query`](https://github.com/w3c/json-ld-bp/issues/96) of the context URL, or in [the address itself](https://github.com/w3c/json-ld-bp/issues/83).
- Whether [the server should check that hash](https://github.com/w3c/json-ld-bp/issues/95) too.
- How a context can [describe itself](https://github.com/w3c/json-ld-bp/issues/98): its version, publisher and origin.

The draft says "referenced context" where I say "remote context". A context URL is first of all a name, and the network is only one of the ways to look it up.

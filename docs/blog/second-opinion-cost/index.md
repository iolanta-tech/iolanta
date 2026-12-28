---
title: What does a second opinion cost?
description: When one AI agent asks a stronger one for advice, the price depends on what the adviser has to read.
date: "2026-12-28"
hide: [navigation, toc]
---

# What does a second opinion cost? <small>December 28, 2026</small>

An AI agent does not have to do all the thinking itself. A cheaper model can do the work and ask a stronger one for advice when it gets stuck.

[Reasoning is expensive](/blog/rational-decisions/), and that is why rationality is bounded. Asking for advice looks like a way to stretch the bounds: pay for the strong mind only at the hard moments. But an adviser has to understand the situation first. What does it get to read, and what does that cost?

## I assumed it was a short question

[:simple-claude: Claude Code](https://code.claude.com/docs/en/overview) has an [advisor](https://code.claude.com/docs/en/advisor): the main model decides when to consult a second model. I imagined a colleague leaning over to ask a quick question.

What the advisor gets is the full conversation, including every tool call and result. Claude Code does not cache that reading, so each call pays for the whole transcript again.

<figure>
  <video controls muted playsinline preload="metadata" poster="advisor.png" width="540" style="max-width: 100%; height: auto" aria-label="Animation: what the adviser reads" aria-describedby="advisor-animation-text">
    <source src="advisor.mp4" type="video/mp4">
    <a href="advisor.mp4">Download the animation</a>
  </video>
  <figcaption id="advisor-animation-text">Assumed: a short question to Fable beside a long conversation with Opus. Actual: as the conversation grows, Fable reads all of it on each of three calls. That is 50k tokens for $0.40, 100k for $0.80 &amp; 200k for $1.60, or $2.80 in total. Fable input costs $8 per million tokens uncached &amp; $0.20 read from cache.</figcaption>
</figure>

This particular tool is on its way out. It turns off on January 5, 2027 (UTC) for Claude subscriptions & Console accounts, and on January 20 for some cloud & marketplace accounts. The documentation recommends choosing a single strong model instead. The question outlives the tool.

## When is advice cheaper?

Take a session that grows to 200k tokens, of which the main model writes 50k. The main model is Opus 5.6 and the adviser is Fable 5.2. These are [:simple-anthropic: Anthropic's prices](https://platform.claude.com/docs/en/about-claude/pricing) per million tokens on December 28, 2026:

| | Opus 5.6 | Fable 5.2 |
| --- | ---: | ---: |
| Input, not cached | $4.00 | $8.00 |
| Input, written to the 1-hour cache | $8.00 | $16.00 |
| Input, read from cache | $0.20 | $0.20 |
| Output | $20.00 | $40.00 |

My estimate of what each option adds to the cost of using Opus alone:

| Option | Extra cost |
| --- | ---: |
| One late call, at 200k tokens | about $1.70 |
| Fable for the whole session | about $2.60 |
| Three calls, at 50k, 100k & 200k tokens | about $3.00 |

The last figure is higher than the $2.80 in the animation because it includes about $0.24 for the advice itself.

This assumes 2k tokens of advice per call, a cache that never expires, and equal token use by both models. Real sessions will differ, but the pattern is clear:

- One late call is still cheaper than using the stronger model throughout.
- By the third call, the saving is gone. The "expensive" model reads its own history from cache, while the "cheap" arrangement keeps paying full price for it.

Caching the adviser's reading is not a free fix, because the cache must be written before it can be read. The [API version of the tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/advisor-tool) offers it as an option, and its documentation puts the break-even point at roughly three calls.

## What should the adviser know?

Price follows from a design decision: how much context does the adviser receive? Here are three other tools. This is not a complete survey.

| Tool | What the adviser reads | What the documentation says about caching |
| --- | --- | --- |
| [rpiv-advisor](https://pi.dev/packages/@juicesharp/rpiv-advisor) for the [Pi](https://pi.dev) coding agent | The whole conversation branch, or its summary where Pi has compacted it. The README warns that the branch "is billed against the reviewer model on every call". | Repeated consultations [hit the prompt cache](https://github.com/juicesharp/rpiv-mono/blob/main/packages/rpiv-advisor/CHANGELOG.md) on OpenAI-family providers. |
| [:simple-githubcopilot: GitHub Copilot Fusion](https://docs.github.com/en/copilot/concepts/models/copilot-fusion) | "Models that assist, such as a reviewer, receive only the context they need." GitHub does not say what that includes. | The main conversation stays on one model when possible, to reuse its cache. |
| [Oracle](https://ampcode.com/news/oracle) in [Amp](https://ampcode.com), announced in 2025 | A read-only subagent. The announcement does not say what context it gets, and I found no current documentation for it. | |

Sending everything is the safe choice: the adviser may notice what the main agent missed. Sending a selection is cheaper, but the agent that is stuck may also be the one deciding what matters. If it knew which detail was important, it might not need advice.

## Could the adviser ask instead of reread?

A transcript is a record of how the agent got here. The adviser mostly needs to know where "here" is: the goal, the constraints, what was tried, what failed. Suppose the agent kept those as explicit knowledge, such as a small graph of facts & their sources. The adviser could then query what it needs, including facts the main agent did not think to mention. I have not tested this. Keeping such a graph has a cost too, and it may lose exactly the detail that matters.

## Before you add a second model

1. What context does it get?
2. Is that context cached?
3. How often is it called, and who decides?

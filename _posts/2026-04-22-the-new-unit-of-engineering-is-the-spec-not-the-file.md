---
layout: post
title: "The New Unit of Engineering Is the Spec, Not the File"
date: 2026-04-22
categories: data-engineering
tags: []
canonical_url: "https://medium.com/@think-data/the-new-unit-of-engineering-is-the-spec-not-the-file-c901023a5145"
original_url: "https://medium.com/@think-data/the-new-unit-of-engineering-is-the-spec-not-the-file-c901023a5145"
---

### The New Unit of Engineering Is the Spec, Not the File

Over the last six months, I’ve watched engineering teams quietly reorganize around a simple but uncomfortable idea: *The primary unit of software development is no longer the code file — it’s the executable spec.*

> In this model, engineers don’t “write code assisted by AI.”

They design **high-quality, testable specifications**, and coding agents act like junior engineers that implement, test, and iterate against those specs.

> I call this **Spec-Driven Development (SDD) with coding agents**.

Not the “AI writes everything for you” fantasy — but a systems-level shift where:

- humans define intent precisely
- agents execute and iterate
- verification systems enforce correctness

If you lead platforms or engineering orgs, this isn’t an ML experiment. It’s an **operating model change**.

### Why SDD Is Emerging Now

**Two shifts collided:** *First*, *LLMs* ***became strong enough to generate non-trivial, multi-file software scaffolds and iteratively debug them***.

**Second**, the ecosystem around them matured:

- sandboxed execution environments
- agent orchestration frameworks
- spec authoring and evaluation tooling

Together, they enable something new: **safe execution loops for AI-generated changes**. At the same time, real-world usage has exposed a constraint: Agents are powerful — but inconsistent. They fail silently, drift from intent, and struggle with ambiguity.

That forces a shift away from “prompting well” toward something more structured: *Formalized specs + automated verification pipelines.*

---

*Originally published on [Medium](https://medium.com/@think-data/the-new-unit-of-engineering-is-the-spec-not-the-file-c901023a5145).*

---
layout: post
title: "Your Data Is “High Quality.” So Why Is Your LLM Still Hallucinating?"
date: 2026-05-11
categories: data-engineering
tags: []
series: \"AI Engineering"
canonical_url: "https://medium.com/@think-data/your-data-is-high-quality-so-why-is-your-llm-still-hallucinating-947d107e2bf2"
original_url: "https://medium.com/@think-data/your-data-is-high-quality-so-why-is-your-llm-still-hallucinating-947d107e2bf2"
---

### Your Data Is “High Quality.” So Why Is Your LLM Still Hallucinating?

A few months ago, I was debugging an internal support assistant that kept returning the wrong refund policy to customers.

**Read here for free**: **non-member link**

The strange part? The pipeline looked *healthy*.

- Every schema check passed
- Critical fields were non-null
- Referential integrity was intact
- Freshness SLAs were green
- The warehouse dashboards looked perfect

But the model responses were still unreliable.

Sometimes it referenced the wrong product version.

Sometimes it mixed policies from different regions.

Sometimes it confidently answered questions using half-parsed HTML fragments.

The issue wasn’t the LLM. It was the data.

More specifically: **the data was technically valid for humans and warehouses — but not interpretable for an LLM.**

That distinction is becoming one of the most important engineering problems in modern AI systems.

#### Traditional Data Quality Stops Too Early

Most data platforms were designed for analytics systems, not language models.

Classical checks answer questions like:

- Is the column nullable?
- Does the schema match?
- Are foreign keys valid?
- Is the data fresh?
- Are duplicate records present?

Those checks matter. But none of them answer the question that actually matters in an LLM pipeline:

> Can the model reliably understand this input the way a human intended?

That’s a completely different problem.

You can have perfectly valid structured data that becomes semantic chaos once tokenized and fed into a model. And in production systems, that happens constantly.

### \`The Real Failure Modes I See in Production

After working on AI-oriented data systems across support tooling, legal automation, retrieval pipelines, and internal developer assistants, the same issues appear repeatedly.

Not because the models are bad. Because the input data is fundamentally hostile to interpretation.

#### 1. HTML Garbage Everywhere

A support article might look clean in a browser.

Underneath?

It contains:

- inline JavaScript
- hidden menus
- escaped entities
- duplicated DOM text
- malformed spacing
- accessibility tags
- broken OCR artifacts

Humans subconsciously ignore that noise. LLMs do not. A model sees every token. That means junk becomes part of the semantic signal.

#### 2. Missing Context Metadata

This one is brutal in enterprise systems.

You retrieve a document chunk that says:

> “This policy no longer applies after April.”

Great.

Which policy?

Which country?

Which product line?

Which year?

Without metadata like locale, timestamps, source systems, or version lineage, the model has no grounding context.

Humans infer missing context from experience. LLMs infer statistically. That difference matters.

#### 3. Tokenization Problems Nobody Monitors

Teams monitor row counts.

They monitor null percentages.

They monitor DAG runtimes.

Almost nobody monitors tokenizer behavior.

But tokenization issues silently destroy AI systems.

Examples:

- giant unbroken strings
- malformed UTF characters
- OCR spacing corruption
- flattened tables
- excessive whitespace
- gigantic JSON blobs

These explode token counts unpredictably.

Now your carefully engineered prompt truncates halfway through the important section. And suddenly the model “hallucinates.”

#### 4. Tables Flattened into Semantic Soup

One of the worst offenders.

A relational table gets flattened into text like this:

```
Product A | Region EU | Refund 30
Product B | Region US | Refund 14
```
Then chunked badly.

Then embedded.

Then retrieved partially.

Now the model combines the wrong refund duration with the wrong region.

Not because retrieval failed. Because the structure was destroyed upstream.

---

*Originally published on [Medium](https://medium.com/@think-data/your-data-is-high-quality-so-why-is-your-llm-still-hallucinating-947d107e2bf2).*

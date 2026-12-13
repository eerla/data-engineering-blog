---
layout: post
title: "Data quality checks are useless if your data isn’t interpretable by an LLM"
date: 2026-05-16
categories: data-engineering
tags: []
series: \"AI Engineering"
canonical_url: "https://medium.com/@think-data/data-quality-checks-are-useless-if-your-data-isnt-interpretable-by-an-llm-817c4e50f413"
original_url: "https://medium.com/@think-data/data-quality-checks-are-useless-if-your-data-isnt-interpretable-by-an-llm-817c4e50f413"
---

### Data quality checks are useless if your data isn’t interpretable by an LLM

#### without clear structure and context, checks can’t guarantee reliable model outputs.

One of the biggest mistakes teams make with LLM systems is assuming “clean data” means “usable data.”

Read here for here: **Non member link**

I’ve seen pipelines with perfect schema compliance produce completely unreliable AI outputs.

Every quality check passed:

- no nulls
- valid types
- correct partitions
- healthy freshness metrics

But the model still hallucinated.

Why?

Because traditional data quality checks validate structure.

LLMs care about interpretability.

If your documents lose context during ingestion, if your tables flatten poorly, if your tokenization explodes, or if your metadata disappears somewhere in the pipeline, the model is effectively reading corrupted input — even if your warehouse says the dataset is healthy.

That’s becoming a major shift in modern data engineering. We now need pipelines optimized not just for humans and dashboards, but for machine interpretation itself.

> ***🚨 HIRING: Tech Talent***
> *💰 $50–$120/hr | 🔥 Multiple Roles*

> *Frontend • Backend • Full Stack • Mobile • AI/ML • DevOps*
> *👉* ***Apply Here***

#### Traditional Data Quality Stops Too Early

Most data platforms were designed around structured analytics workloads.

The assumptions were straightforward:

- enforce schemas
- validate nullability
- maintain referential integrity
- track freshness
- deduplicate records

Those checks still matter. They always will. But LLM systems introduce a completely different requirement:

> Can the model reliably interpret the meaning of the input the way humans intended?

That’s not the same thing as syntactic correctness. A dataset can be perfectly valid from a warehouse perspective and still become semantic noise once tokenized and fed into a model. And in production AI systems, that happens constantly.

#### What Makes Data “Unreadable” to an LLM?

Over the last couple of years, I’ve worked on AI-oriented pipelines for:

- support knowledge bases
- legal contract ingestion
- retrieval systems
- KYC workflows in finance
- internal developer assistants

The failure patterns are surprisingly consistent. Not because the models are inherently bad — but because the input data is often hostile to interpretation.

#### 1. Noisy Text and Broken Formatting

Humans are incredibly good at filtering noise.

LLMs are not.

A support article that looks fine in a browser may actually contain:

- inline JavaScript
- hidden navigation text
- malformed HTML
- escaped entities
- OCR artifacts
- duplicated DOM content
- inconsistent punctuation and spacing

To a model, all of that becomes part of the semantic signal. That means garbage formatting can directly influence retrieval quality and generation accuracy.

#### 2. Missing Metadata

These causes subtle but dangerous failures.

Imagine retrieving a document chunk that says:

> “This policy no longer applies after April.”

Without metadata, the model has no way to know:

- which region?
- which product?
- which year?
- which regulatory framework?

Humans infer missing context naturally. LLMs infer statistically. That difference matters.

#### 3. Tokenization Problems Nobody Monitors

Most teams monitor:

- DAG runtimes
- row counts
- freshness
- null percentages

Almost nobody monitors tokenizer behavior. But tokenization issues quietly break AI systems all the time.

Examples include:

- giant unbroken strings
- malformed UTF characters
- flattened JSON blobs
- OCR spacing corruption
- excessively long tables
- repeated whitespace patterns

These dramatically increase token counts, cause truncation, and distort retrieval behavior. The result is usually blamed on “hallucinations,” even though the model never saw the full context in the first place

#### 4. Flattened Tables and Lost Structure

This is especially common in enterprise pipelines. Structured tables get converted into giant blocks of text like this:

```
Product A | Region EU | Refund 30
Product B | Region US | Refund 14
```
Then chunked badly. Then embedded. Then partially retrieved.

Now the model combines the wrong refund duration with the wrong region because the original structure was destroyed upstream.

The retriever technically worked. The data structure did not.

#### Interpretability Is a Data-Quality Metric

This is the shift I think more engineering teams need to make. Traditional data quality validates structure. LLM-readiness validates interpretability.

Interpretability means the model can reliably map input text to the intended semantic meaning.

That depends on things like:

- clean structure
- metadata richness
- tokenizer compatibility
- entity disambiguation
- chunking strategy
- provenance tracking
- semantic consistency

Without those signals, passing schema validation doesn’t mean much.

### What We Started Doing Differently

The biggest reliability improvements came from treating preprocessing as a model-aware system instead of a generic ETL stage.

#### 1. Canonicalize Content Upstream

Never feed raw enterprise text directly into an LLM pipeline. We aggressively normalize content before embedding or prompting.

That includes:

- HTML cleanup
- OCR correction
- whitespace normalization
- table extraction
- entity linking
- locale normalization

Example PySpark cleanup step:

```
from pyspark.sql.functions import udf, col
from bs4 import BeautifulSoup
import re
def clean_html(text):
    if not text:
        return None
    # Remove HTML + inline JS/CSS
    soup = BeautifulSoup(text, "lxml")
    for script in soup(["script", "style"]):
        script.decompose()
    cleaned = soup.get_text(separator=" ")
    # Collapse whitespace
    cleaned = re.sub(r'\s+', ' ', cleaned).strip()
    # Simple OCR cleanup
    cleaned = cleaned.replace('ﬁ', 'fi').replace('-', '-')
    return cleaned
clean_html_udf = udf(clean_html)
df = df.withColumn(
    "canonical_text",
    clean_html_udf(col("raw_html"))
)
```
That alone significantly improved retrieval quality. Not because the model changed. Because the signal became cleaner.

#### 2. Make Tokenization Explicit

One of the easiest improvements you can make: **Measure token counts before inference. Not after.**

Using the target model’s tokenizer during preprocessing helps detect:

- truncation risks
- malformed records
- OCR corruption
- oversized chunks
- prompt-budget failures

Example:

```
import tiktoken
enc = tiktoken.encoding_for_model("gpt-4o")
df = df.withColumn(
    "token_count",
    call_udf(
        lambda s: len(enc.encode(s or "")),
        StringType()
    )
)
```
We now monitor token distributions the same way we monitor table sizes or pipeline latency.

#### 3. Use Embeddings as a Validation Signal

Most teams use embeddings only for retrieval. We started using them for quality checks.

After canonicalization, we precompute embeddings and compare them against trusted exemplars.

That helps identify:

- semantic drift
- duplicated records
- corrupted OCR
- wrong-language content
- malformed chunks
- unexpected outliers

Example:

```
from sentence_transformers import SentenceTransformer
model = SentenceTransformer('all-MiniLM-L6-v2')
df = df.withColumn(
    "embedding",
    call_udf(
        lambda s: model.encode(s).tolist(),
        ArrayType(FloatType())
    )
)
```
Low-similarity records get flagged for human review before entering retrieval systems.

---

*Originally published on [Medium](https://medium.com/@think-data/data-quality-checks-are-useless-if-your-data-isnt-interpretable-by-an-llm-817c4e50f413).*

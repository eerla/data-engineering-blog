---
layout: post
title: "Most RAG Systems Don’t Fail Because Retrieval Is Bad — They Fail Because We Destroyed the Context…"
date: 2026-05-09
categories: data-engineering
tags: []
series: \"AI Engineering"
canonical_url: "https://medium.com/@think-data/most-rag-systems-dont-fail-because-retrieval-is-bad-they-fail-because-we-destroyed-the-context-ca4ed91b926c"
original_url: "https://medium.com/@think-data/most-rag-systems-dont-fail-because-retrieval-is-bad-they-fail-because-we-destroyed-the-context-ca4ed91b926c"
---

### Most RAG Systems Don’t Fail Because Retrieval Is Bad — They Fail Because We Destroyed the Context Before Retrieval Ever Started

*Why chunking strategy matters more than most teams realize.*

Read here for free: **non-member link**

I’ve rebuilt RAG and search systems for internal developer assistants, support platforms, and document-heavy workflows where correctness actually matters. And over time I’ve noticed something interesting:

When RAG systems fail in production, teams usually blame:

- embeddings
- vector databases
- retrieval quality
- rerankers
- prompt engineering
- the LLM itself

But in practice, the root problem is usually much more boring. We chopped documents into meaningless fragments long before retrieval ever happened.

> The model isn’t “hallucinating” because it’s malicious or unintelligent. It’s hallucinating because we handed it incomplete thoughts.

A lot of RAG systems still treat chunking as a preprocessing detail instead of what it actually is: **a semantic modeling problem.**

The common pattern looks something like:

- split every N tokens
- add overlap
- embed
- store in vector DB
- retrieve top k

Simple. Fast. Usually wrong. Because documents are not naturally organized into fixed token windows.

Meaning lives inside:

- paragraphs
- tables
- sections
- code blocks
- relationships between adjacent statements
- temporal context
- document structure

Once those relationships are broken, retrieval quality drops dramatically — even if your embeddings are excellent.

The easiest way to break a RAG system is to split information at the wrong boundary.

I see this constantly in production systems.

`"The contract terminates if the vendor is in material breach and fails to cure within 30 days."`
Now imagine your chunker splits after:

`"...material breach and"`
One chunk contains:

`"...fails to cure within 30 days"`
Individually, both chunks become semantically weak. Together, they define the actual business condition.

This gets even worse with tables. If chunking breaks rows or separates headers from values, embeddings lose structural meaning almost immediately.

A retriever may still surface the chunk, but the model now sees disconnected numbers without relational context.

Source repositories are another common disaster.

Breaking functions in half creates chunks that:

- don’t compile mentally
- lose dependency context
- remove variable definitions
- destroy surrounding implementation intent

The embedding may still look “close enough,” but the semantic precision is gone.

One mistake I see often is treating RAG like:

`retrieve → prompt → answer`
Production-grade RAG systems are much more like:

```
Ingest
→ Chunk
→ Embed
→ Index
→ Retrieve
→ Rerank
→ Stitch
→ Prompt
→ Generate
→ Verify
```
Chunking sits near the beginning of that pipeline. If it damages context early, every downstream stage inherits weaker signals.

No reranker can fully recover meaning that was never preserved.

The biggest improvement I’ve seen in RAG reliability comes from treating chunking as structure-aware instead of token-aware.

That means preserving:

- paragraphs
- headings
- sections
- table integrity
- code blocks
- logical boundaries

instead of blindly slicing token ranges.

The goal is simple:

> preserve the semantic unit humans naturally interpret together.

A naive chunker usually:

- splits by character count
- ignores document structure
- loses relationships between adjacent statements
- emits little metadata

A better chunker:

- respects sentence/paragraph boundaries
- keeps tables and code atomic
- uses controlled overlap
- attaches metadata for reconstruction later

Something conceptually closer to this:

````
from typing import List, Dict
import spacy
nlp = spacy.load("en_core_web_sm")
def semantic_chunks(text: str, doc_id: str, max_tokens=800, overlap_ratio=0.2):
    doc = nlp(text)
    paras = [p.text.strip() for p in text.split("\n\n") if p.text.strip()]
    chunks = []
    overlap_tokens = int(max_tokens * overlap_ratio)
    current = ""
    chunk_id = 0
    for p in paras:
        is_code = p.startswith("```") or "\t" in p or p.count("|") > 2
        if is_code:
            if current:
                chunks.append((current, chunk_id))
                chunk_id += 1
                current = ""
            chunks.append((p, chunk_id))
            chunk_id += 1
            continue
        if len(current) + len(p) < max_tokens:
            current += ("\n\n" + p) if current else p
        else:
            chunks.append((current, chunk_id))
            tail = current.split()[-overlap_tokens:]
            current = " ".join(tail) + " " + p
            chunk_id += 1
    if current:
        chunks.append((current, chunk_id))
    return [
        {
            "doc_id": doc_id,
            "chunk_id": f"{doc_id}#{cid}",
            "text": txt
        }
        for txt, cid in chunks
    ]
````
The important part here isn’t the implementation itself.

It’s the philosophy:

- preserve coherence
- preserve adjacency
- preserve recoverability

Small overlap between chunks is incredibly important.

Without overlap:

- sentence continuity disappears
- pronoun references break
- multi-step reasoning fragments

Too much overlap creates redundancy and retrieval noise.

In practice, I’ve had good results with:

- 10–30% overlap
- hierarchical chunking
- multiple retrieval granularities

For example:

- retrieve precise paragraph chunks for accuracy
- retrieve larger section chunks for coherence

Then combine them intelligently.

Even good retrieval isn’t enough.

A retriever returning:

- chunk A
- chunk B
- chunk C

doesn’t mean the model can synthesize them correctly.

Especially if:

- they came from different sections
- contain contradictory context
- lost ordering information
- depend on adjacent text

This is why stitching becomes critical.

The best RAG systems I’ve worked on don’t simply return isolated chunks.

They:

- group related chunks
- reassemble nearby sections
- preserve original ordering
- deduplicate overlap
- attach provenance

Conceptually:

`retrieve → rerank → reconstruct context → prompt`
That reconstruction stage is where a lot of hallucination reduction actually happens. Because you’re restoring the local semantic neighborhood the document originally had.

Dense retrieval alone usually isn’t enough.

Production systems increasingly combine:

- sparse retrieval (BM25/Elastic)
- dense vector search
- cross-encoder reranking

The pattern typically looks like:

1. broad retrieval for recall
2. reranking for precision
3. stitching for coherence

The retriever’s job is not to be perfect. Its job is to surface enough useful candidates for the later stages.

Another major issue:

Most RAG pipelines only retrieve documents. But answers depend on much more than documents.

You also need:

- user intent
- conversation history
- system instructions
- timestamps
- provenance
- role context

Without runtime context, even correctly retrieved chunks become ambiguous.

One thing I strongly recommend:

> Always include provenance markers in the final context.

Something like:

```
[doc_17#section_4]
[policy_2#refund_rules]
[source_api#timestamp]
```
Then explicitly instruct the model:

> answer only from provided context.

This doesn’t eliminate hallucinations completely.

But it significantly improves:

- traceability
- auditability
- reviewer confidence

especially in regulated environments.

This is the part many teams underestimate.

Most RAG reliability gains don’t come from swapping:

- embedding models
- vector databases
- orchestration frameworks

They come from:

- cleaner chunking
- better metadata
- stronger retrieval structure
- improved context assembly
- validation workflows

In other words:

> the boring infrastructure work matters more than the flashy model work.

If I inherited a struggling RAG system tomorrow, I’d audit these areas before touching the model itself:

- Are semantic boundaries preserved?
- Are tables/code blocks treated atomically?
- Is overlap controlled properly?
- Is metadata rich enough for reconstruction?
- Do we retrieve at multiple granularities?
- Are retrieved chunks stitched coherently?
- Is provenance included?
- Are prompts carrying runtime context?
- Are we testing end-to-end conversations instead of isolated retrieval?

Those usually explain far more production issues than embedding quality does.

Even with larger-context models, chunking still matters.

Because long context does not solve:

- retrieval precision
- provenance
- ranking quality
- structural organization
- latency
- cost
- semantic coherence

Larger windows reduce pressure. They don’t remove the need for good information architecture.

I increasingly think chunking should be treated the same way we treat schema design in data engineering. Because both define how meaning survives through a system.

Bad schemas create downstream chaos. Bad chunking does the same thing for RAG.

If your retrieval system feels unreliable, don’t immediately blame the vector database or the model. Start by looking at how you broke the document apart in the first place.

*If you’re building data platforms, exploring analytics, or just love thinking about how data actually tells a story, feel free to follow or leave a clap 👏. It’s a small signal, but it helps me keep writing honest, example-driven content about data modeling, fact tables, dimensions, and the patterns that make analytics work.*

*Thanks for reading and for keeping curiosity alive ❤️.*

**Visit my site:**

**Data Engineering Roadmap — Guru, Eerla | Data Engineering**

**Data Engineering Skills Guide — Guru, Eerla | Data Engineering**

Hey, Sunil here. I wanted to take a moment to thank you for reading until the end and for being a part of this community. Did you know that our team run these publications as a volunteer effort to over 3.5m monthly readers? We don’t receive any funding, we do this to support the community.

If you want to show some love, please take a moment to follow me on LinkedIn, TikTok, Instagram. You can also subscribe to our weekly newsletter. And before you go, don’t forget to clap and follow the writer️!

---

*Originally published on [Medium](https://medium.com/@think-data/most-rag-systems-dont-fail-because-retrieval-is-bad-they-fail-because-we-destroyed-the-context-ca4ed91b926c).*

---
layout: post
title: "Stop Copying FAANG Architectures — You’re Not FAANG"
date: 2026-04-07
categories: data-engineering
tags: []
series: \"System Design"
canonical_url: "https://medium.com/@think-data/stop-copying-the-uber-stack-youre-not-running-at-uber-scale-baa3f95b1484"
original_url: "https://medium.com/@think-data/stop-copying-the-uber-stack-youre-not-running-at-uber-scale-baa3f95b1484"
---

### Stop Copying FAANG Architectures — You’re Not FAANG

#### Most teams don’t fail because they picked bad tools.

They fail because they copied systems built for millions of continuous location updates, real-time matching, and surge logic — then tried to run them on periodic updates and simple proximity queries.

### The Problem

I joined a team building a delivery platform.

They wanted “Uber-like” live tracking — drivers on a map, nearby matching, real-time updates.

Instead of solving the problem directly, they went all in on “the Uber stack”: multi-cluster streaming, real-time processing, custom geo layers.

Six months later, reality hit. Infrastructure costs were high. Pipelines were brittle. Feature velocity stalled.

**The business wanted analytics. It got distributed systems problems.**

### Why This Keeps Happening

Engineering blogs from Uber are compelling.

They show:

- elegant systems
- massive scale
- clean architecture diagrams

But those systems assume:

- continuous high-frequency updates
- strict real-time decisions
- large infra + SRE teams

Most companies have none of those.

**Copying the architecture doesn’t give you the outcomes. It gives you the overhead.**

### The Mismatch That Matters

This isn’t about tools. It’s about context.

**Scale** Uber: millions of events/sec Most teams: thousands to low millions *per day*

**Latency** Uber: milliseconds matter You: seconds are acceptable

**Team** Uber: dedicated infra org You: a few engineers wearing multiple hats

**Goal** Uber: optimize at extreme scale You: ship value fast

**Reality:** You don’t need extreme systems. You need reliable ones.

### Where It Breaks

The failure pattern is predictable. You start simple. Then add streaming. Then real-time processing. Then distributed state.

Each layer feels justified. Together, they create a system that’s harder to understand, harder to debug, and harder to evolve.

### Overengineering

Multi-cluster setups. Custom processing. Bespoke orchestration.

Each adds:

- hidden coupling
- new failure modes
- debugging overhead

**If you’re guessing, you’re overengineering.**

### Cost Blowouts

You start paying for:

- unused capacity
- always-on compute
- cross-region traffic

Even when traffic is low.

### Fragility

Failures stop being obvious.

You get:

- stale location data
- ordering issues
- replay inconsistencies

The worst kind of bugs — the ones that don’t fail cleanly.

### Slower Delivery

This is where teams actually lose.

Engineers stop building product.

They start maintaining infrastructure.

### The Geo-Location Trap (Most Common Mistake)

Let’s make this concrete.

You’re building:

- “Show nearby drivers”
- “Find stores within 5–10 km”
- “Update location every few seconds”

So, you think real-time system.

Streaming. Geo pipelines. Distributed state.

**You don’t need that.** You need a query.

Most of these problems can be solved with:

- Postgres + PostGIS
- Elasticsearch geo queries
- periodic updates (5–30 sec)

```
SELECT *
FROM locations
WHERE ST_DWithin(
    coordinates,
    ST_MakePoint(:lng, :lat)::geography,
    5000
);
```
Simple. Fast. Maintainable.

Uber doesn’t do this because their problem is different.

They need to answer:

> **“What is the best driver for this rider — right now — under constantly changing conditions?”**

That’s a real-time, global optimization problem. Most teams are not solving that.

### Concrete Mistakes (You’ll Recognize These)

### 1) Multi-cluster streaming (when you don’t need it)

Running Kafka across regions for a single-region workload.

**Better:** single cluster or managed streaming. Same outcome. Less pain.

### 2) Custom orchestration

Starts simple. Turns into:

- retry chaos
- scheduling bugs
- unclear failures

**Better:** managed workflows or simple DAGs

### 3) Bespoke storage layers

Sounds powerful.

Becomes:

- consistency issues
- upgrade risk
- long-term maintenance

**Better:** Lakehouse formats or managed warehouses

> **The Only Strategy That Works Start simple. Replace only when data forces you to.**

### Practical Rules

Use managed services first Enforce schemas and contracts Measure cost and reliability early Replace only with proof

**If you can’t measure it, you shouldn’t build it.**

### Small Fix, Big Impact

Most systems don’t break because of scale. They break because of bad discipline.

Example: schema enforcement at ingest.

Instead of silent failures and inconsistent data:

```
schema = StructType([...])
df = spark.read.schema(schema).json("/data/raw/events/")
df = df.withColumn("event_date", F.to_date("event_ts"))
df.write \
  .format("delta") \
  .mode("append") \
  .partitionBy("event_date") \
  .option("mergeSchema", "false") \
  .save("/lakehouse/events/")
```
Simple changes:

- explicit schema
- controlled evolution
- predictable writes

### CI for Schema Compatibility

Instead of discovering breakage in prod:

```
def test_schema_compat():
    current = load("producer.avsc")
    expected = load("expected.avsc")
    assert is_compatible(current, expected)
```
**Cheap guardrails > expensive outages.**

### When You Should Build Custom

Only if all are true:

- Managed solution lacks a critical capability
- You can prove cost advantage over time
- You have ops capacity to run it
- You’ve tested it with real data

Miss one → don’t build it.

### What Actually Delivers Value

Not infrastructure.

**Discipline.**

- data contracts
- schema evolution
- observability
- clear ownership

These scale better than systems.

### The Direction of the Industry

It’s not more custom infra.

It’s:

- better metadata
- stronger contracts
- automated governance

The gap between Uber-level systems and managed stacks is shrinking.

The gap between disciplined teams and chaotic ones is growing.

### Practical Rule of Thumb

Prefer simple systems Optimize for time-to-value Measure before scaling Add complexity only when proven

### Final Take

Uber’s architecture is impressive because it solves extreme constraints: continuous global location streams, real-time matching, and tight latency SLAs.

Most teams don’t have those problems.

Copying it doesn’t make you scalable.

**It makes your system heavier, more fragile, and harder to operate.**

#### One-Line Summary: Build for your scale — not Uber’s.

***If you’re building data platforms, exploring analytics, or just love thinking about how data actually tells a story, feel free to follow or leave a clap 👏. It’s a small signal, but it helps me keep writing honest, example-driven content about data modeling, fact tables, dimensions, and the patterns that make analytics work.***

***Thanks for reading and for keeping curiosity alive ❤️.***

---

*Originally published on [Medium](https://medium.com/@think-data/stop-copying-the-uber-stack-youre-not-running-at-uber-scale-baa3f95b1484).*

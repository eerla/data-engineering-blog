---
layout: post
title: "There Are 5 Types of CDC Techniques — But Most Engineers Use the Wrong One"
date: 2026-05-28
categories: data-engineering
tags: []
canonical_url: "https://medium.com/@think-data/there-are-5-types-of-cdc-techniques-but-most-engineers-use-the-wrong-one-53c37b97d8da"
original_url: "https://medium.com/@think-data/there-are-5-types-of-cdc-techniques-but-most-engineers-use-the-wrong-one-53c37b97d8da"
---

### CDC Technique #2 — Log-Based CDC

This is the technique most engineers eventually migrate to. It became popular because timestamp CDC could not guarantee correctness.

#### The big architectural shift

Instead of asking:

> “Which rows changed?”

We ask:

> “Which transactions committed?”

This changes everything.

#### Shopify-style architecture

Postgres WAL

↓

Debezium

↓

Kafka

↓

Warehouse + downstream systems

Common tooling:

- Debezium: A**n open‑source, log‑based Change Data Capture (CDC) platform** that streams every row‑level change from your databases
- Apache Kafka: A distributed, fault‑tolerant commit‑log system that lets you stream, store, and process real‑time data at massive scale.

#### What CDC events actually look like

```
{
  "op": "u",
  "before": {
    "status": "PENDING"
  },
  "after": {
    "status": "SHIPPED"
  },
  "updated_at": "10:20"
}
```
The database transaction log becomes the source of truth.

#### Warehouse consumer example

from kafka import KafkaConsumer

import json

consumer = KafkaConsumer(

"orders.cdc",

bootstrap\_servers="localhost:9092",

value\_deserializer=lambda v: json.loads(v.decode())

)

for msg in consumer:

event = msg.value

print(event)

#### Why this technique was invented

Because companies needed:

- real-time updates
- delete handling
- reliable ordering
- scalable event streaming

Timestamp polling could no longer keep up.

#### But now new problems appear

#### ❌ Duplicate events

Kafka is at-least-once.

So this happens:

SHIPPED

SHIPPED (again)

Without idempotency:

- downstream metrics double count
- aggregates drift

#### ❌ Out-of-order events

Network delays can cause:

SHIPPED arrives first

PENDING arrives later

Now warehouse regresses state backward.

Fix:

WHERE incoming.updated\_at > existing.updated\_at

#### ❌ Initial snapshot complexity

CDC streams only future changes.

So engineers must:

1. snapshot current table
2. capture WAL offset
3. start streaming from exact position

Get it wrong → duplicates or data loss.

#### Why log-based CDC became dominant

Because it optimizes for:

- correctness
- low latency
- scale

This is the modern industry standard.

---

*Originally published on [Medium](https://medium.com/@think-data/there-are-5-types-of-cdc-techniques-but-most-engineers-use-the-wrong-one-53c37b97d8da).*

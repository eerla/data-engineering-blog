---
layout: post
title: "Facts Don’t Answer Questions. Dimensions Decide Which Ones Exist!"
date: 2026-02-05
categories: data-engineering
tags: []
canonical_url: "https://medium.com/@think-data/facts-dont-answer-questions-dimensions-decide-which-ones-exist-3f9ffa4874e7"
original_url: "https://medium.com/@think-data/facts-dont-answer-questions-dimensions-decide-which-ones-exist-3f9ffa4874e7"
---

### Facts Don’t Answer Questions. Dimensions Decide Which Ones Exist!

#### Most confusion in data modeling starts with a simple mistake:

we treat *facts* and *dimensions* as the same kind of thing.

They’re not.

> One of them records reality. The other explains it.

Once I stopped thinking in terms of tables and started thinking in terms of **events vs context**, everything clicked — star schemas, snowflakes, and even those mysterious SCD types stopped feeling abstract.

So before talking about schemas or performance or joins, let’s slow down for a moment and get one thing right:

What is a fact, really? And why does everything else orbit around it?

### What Is a Fact (table) ?

A **fact** is something that *happened*.

Not something that describes.

Not something that changes its meaning.

Just an event that occurred at a point in time.

A sale happened.

A login happened.

A network packet was blocked.

Facts are **immutable** by nature. Once they happen, they don’t change — only our interpretation of them might.

From a data perspective, a fact table is just a **log of events**:

- When did it happen?
- How many?
- How much?
- How long?
- How often?

That’s why fact tables usually contain:

- timestamps
- numeric values (amount, count, duration)
- foreign keys pointing outward

Think of a fact table as a **hub** — it doesn’t explain much by itself, but everything important connects through it.

---

*Originally published on [Medium](https://medium.com/@think-data/facts-dont-answer-questions-dimensions-decide-which-ones-exist-3f9ffa4874e7).*

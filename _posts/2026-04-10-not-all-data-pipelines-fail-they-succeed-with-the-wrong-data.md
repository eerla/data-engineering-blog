---
layout: post
title: "Not all Data Pipelines Fail — They Succeed with the Wrong Data"
date: 2026-04-10
categories: data-engineering
tags: []
series: \"AI Engineering"
canonical_url: "https://medium.com/@think-data/not-all-data-pipelines-fail-they-succeed-with-the-wrong-data-65214e96d5c7"
original_url: "https://medium.com/@think-data/not-all-data-pipelines-fail-they-succeed-with-the-wrong-data-65214e96d5c7"
---

I used to think CI/CD for data was “nice to have.”

Then in one week:

- An upstream schema drifted
- An ETL job added duplicate records
- Production jobs are successful

Nothing crashed. **Pipelines stayed “green.” But the data was wrong.**

That’s when it clicked:

> The line between a calm data team and a chaotic one
>
> isn’t tooling — it’s discipline.

And today, that discipline looks like **CI/CD for data**.

Data systems have changed.

We’re no longer dealing with:

- small batch jobs
- stable schemas
- occasional updates

We’re dealing with:

- event-driven pipelines
- constantly evolving data
- real-time or near-real-time expectations

At the same time, tools have matured:

- dbt and modern orchestration
- table formats like Delta / Iceberg
- integrated DataOps platforms

The direction is clear:

> Data is no longer “just pipelines.” It’s **software that needs to be tested, versioned, and deployed**.

Without CI/CD, failures don’t look like exceptions.

They look like this:

A bad join or schema change doesn’t crash anything.

It just poisons downstream dashboards.

You rerun a pipeline and get a different answer.

Now “what changed?” has no clear answer.

Long-running jobs fail halfway. Some data is updated. Some isn’t. Now you have **multiple versions of truth**.

No tests. No rollback. No clear lineage. Fixing one issue turns into days of investigation.

These aren’t edge cases. They’re everyday problems in systems that lack guardrails.

It’s tempting to apply traditional CI/CD patterns directly.

But data systems behave differently:

- **Stateful pipelines** → you deal with checkpoints, offsets, time
- **Schema evolution** → producers change constantly
- **Non-determinism** → randomness, APIs, sampling
- **Heavy backfills** → reprocessing large volumes

This means you need more than just “run tests on PR.” You need **data-aware patterns**.

You don’t need a perfect system. You need a few **high-leverage patterns**.

Store everything in version control:

- SQL models
- pipeline definitions
- schemas and contracts

Every change goes through a PR.

**Why it matters:** Small, reviewable changes are easier to trust — and easier to roll back.

Don’t let schemas drift silently.

Validate changes before they hit production:

- column types
- nullability
- required fields

**If the contract breaks, the deploy should fail.**

If rerunning a job changes results, you don’t have a pipeline — 

you have a risk.

Use patterns like:

- upserts (merge)
- deterministic transformations

**Same input → same output. Every time.**

Don’t wait for production to validate data.

Add layers of testing:

- unit tests for transformations
- integration tests on small datasets
- statistical checks (row counts, null rates, distributions)

**Bad data should fail fast — before it ships.**

Table formats like Delta or Iceberg make a huge difference.

They give you:

- atomic writes
- rollback capability
- reproducible snapshots

**If you can’t rewind data, you can’t debug it.**

Don’t deploy changes everywhere at once.

**Small blast radius → safer systems.**

You shouldn’t rely on someone noticing a broken dashboard.

Track:

- freshness
- completeness
- anomalies in key metrics

**Good systems detect issues before users do.**

The shift is subtle — but powerful.

**Before**

**After**

**CI/CD for data isn’t free.**

It costs:

- engineering time
- compute for testing
- discipline to maintain

But the alternative is worse:

- unreliable dashboards
- broken trust
- expensive incidents

> Most teams don’t pay upfront. They pay later — with interest.

We’re already seeing the next layer:

- automated anomaly detection
- smarter validation using ML
- systems that suggest root causes

But all of that depends on one thing:

> You can’t build intelligent systems on top of unreliable pipelines. CI/CD is the foundation.

You don’t need to do everything at once.

Start small:

- Add schema checks to your PRs
- Run data tests (dbt or similar) on every change
- Version one critical dataset with time travel

That alone will eliminate a surprising amount of chaos.

Data pipelines don’t just move data. They produce decisions.

If those pipelines aren’t:

- tested
- versioned
- reproducible

Then the decisions built on top of them aren’t reliable either.

**CI/CD for data turns pipelines from “best effort” into systems you can trust.**

*If you’re building data platforms, exploring analytics, or just love thinking about how data actually tells a story, feel free to follow or leave a clap 👏. It’s a small signal, but it helps me keep writing honest, example-driven content about data modeling, fact tables, dimensions, and the patterns that make analytics work.*

*Thanks for reading and for keeping curiosity alive ❤️.*

---

*Originally published on [Medium](https://medium.com/@think-data/not-all-data-pipelines-fail-they-succeed-with-the-wrong-data-65214e96d5c7).*

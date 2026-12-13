---
layout: post
title: "I Audited This Cloud Bill — It Had Been Bleeding Money for Months"
date: 2026-03-18
categories: data-engineering
tags: []
canonical_url: "https://medium.com/@think-data/i-audited-this-cloud-bill-it-had-been-bleeding-money-for-months-3f1204959a4c"
original_url: "https://medium.com/@think-data/i-audited-this-cloud-bill-it-had-been-bleeding-money-for-months-3f1204959a4c"
---

### **I Audited This Cloud Bill — It Had Been Bleeding Money for Months**

#### *How we cut \~50% of cost by fixing architecture, not queries*

I used to think cloud cost optimization was a reporting problem.

You know the drill — download billing data, hunt for expensive jobs, fix a few queries, send a report to finance.

Rinse. Repeat. But at one point, the numbers stopped making sense.

We weren’t doing anything *wrong* on paper. Pipelines were running, dashboards were updating, models were training.

And yet, the bill kept climbing.

### The moment it clicked

The turning point was subtle, but important:

> We weren’t overspending because of a few bad queries.

> We were overspending because the **system itself was designed to be expensive**.

- Data was stored in ways that made every query heavy
- Compute was always on, whether we needed it or not
- Nobody had visibility into *who* was spending *what*

That’s when the approach changed.

Cost stopped being something we “optimized.”

It became something we **designed for**.

### Where the money was actually leaking

When I audit a data platform, I don’t start with queries.

I look at three things first:

- Are we storing data in expensive formats by default?
- Are jobs scanning way more data than they need?
- Do teams even know how much their pipelines cost?

In our case, all three answers were… not great.

### What we changed (and why it worked)

This wasn’t one big fix. It was a series of design decisions that compounded.

> 💼 **Get Direct Access To Premium Tech Opportunities.** Work with top companies, earn more, and grow faster — all in one place. 👉 **Apply now before positions close**

### 1. We made cost visible (and owned)

Before this, cloud spend was a shared mystery. After this, it became **per-team, per-job, and impossible to ignore**.

We enforced:

- Mandatory tagging (`team`, `pipeline`, `env`)
- Billing export into analytics (Big Query / Athena)
- Daily dashboards + anomaly alerts

We even blocked infrastructure provisioning if tags were missing.

```
package infra
deny[msg] {
  input.resource_type == "compute_instance"
  not input.tags["team"]
  msg := "compute instances must include a team tag"
}
```
Once teams could see their cost… behavior changed almost immediately.

### 2. We stopped storing data like it was 2015

One of the biggest issues?

We were storing raw data in formats that made every query expensive by default.

- JSON everywhere
- No partitioning
- Every query = full scan

> We moved to a simple rule: If it’s analytics data, it lives in columnar format.

```
# Before: expensive scans, small files
df.write.mode("append").format("json").save("s3://bucket/data/")
# After: partitioned, compressed, efficient
df.coalesce(1) \
  .write \
  .mode("append") \
  .partitionBy("dt", "country") \
  .option("compression", "zstd") \
  .parquet("s3://bucket/data/")
```
This alone reduced both storage and query costs significantly.

### 3. We treated storage like a lifecycle, not a bucket

Most data are only “hot” for a short period.

We implemented:

- Hot → recent data (fast access)
- Warm → less frequent queries
- Cold → archive

And enforced it automatically.

```
{
  "Rules": [
    {
      "ID": "move-to-archive",
      "Filter": { "Prefix": "raw/" },
      "Status": "Enabled",
      "Transitions": [
        { "Days": 30, "StorageClass": "GLACIER" }
      ]
    }
  ]
}
```
No more silent cost growth from forgotten datasets.

### 4. We reduced how much data queries actually touch

This is where most of the real savings came from.

We focused on:

- Partitioning by query patterns
- Column pruning
- Predicate pushdown
- Clustering / Z-ordering

Example:

```
-- BEFORE
CREATE TABLE analytics.events
AS SELECT * FROM raw_events;
-- AFTER
CREATE TABLE analytics.events
PARTITION BY DATE(event_ts)
CLUSTER BY user_id, event_type
AS SELECT * FROM raw_events;
```
Same data. Same queries. **Much less data scanned.**

### 5. We stopped paying for idle compute

This one hurt to admit.

We had clusters running… even when nothing was running.

We switched to:

- Autoscaling clusters
- Auto-termination for idle workloads
- Serverless where possible

And for batch workloads:

- Spot / preemptible instances (with fallback)

```
def get_worker_type():
    try_spot = cloud_api.request_spot(max_price=0.5)
    return "spot" if try_spot else "on-demand"
```
Yes, spot adds complexity. But with checkpointing and retries, the savings were worth it.

### 6. We treated ML and streaming differently

Not all workloads behave the same.

#### ML workloads:

- GPU-heavy
- bursty
- ideal for spot (training)

#### Streaming:

- always-on
- state-heavy
- sensitive to latency

We optimized them differently instead of forcing a single model.

### 7. We built cost into observability

We didn’t just monitor performance anymore.

We monitored **cost per job**.

- CPU/GPU hours
- bytes scanned
- data written

And flagged anomalies automatically. If a job suddenly scans 2x data… we know the same day.

### 8. We automated everything we could

Manual cost control doesn’t scale.

So, we pushed it into the system:

- Autoscaling policies
- Rightsizing based on historical usage
- Cost-aware scheduling

Non-critical jobs? → run on spot Critical pipelines? → run on stable nodes

### Before vs After

**Before:**

- JSON data, no partitions
- Always-on clusters
- No tagging or attribution
- Monthly cost surprises

**After (\~12 weeks later):**

- Columnar, partitioned data (-30% storage)
- Autoscaling + spot (-45% compute)
- Lifecycle policies (predictable storage growth)
- Per-team cost visibility

**Result:**

- \~50% cost reduction
- 70% improvement in cost predictability

### What actually matters

- Cost is not a query problem — it’s a system design problem
- You can’t optimize what you can’t attribute
- Reducing scanned data is the fastest way to save money
- Spot compute works — if your system is designed for failure
- Automation beats manual governance every time

Most teams treat cost like something you clean up later. The best teams treat it like latency or reliability — something you design for from day one.

Because once your system scales, bad cost decisions don’t just grow…

they compound.

***If you’re building data platforms, exploring analytics, or just love thinking about how data actually tells a story, feel free to follow or leave a clap 👏. It’s a small signal, but it helps me keep writing honest, example-driven content about data modeling, fact tables, dimensions, and the patterns that make analytics work.***

***Thanks for reading and for keeping curiosity alive ❤️.***

---

*Originally published on [Medium](https://medium.com/@think-data/i-audited-this-cloud-bill-it-had-been-bleeding-money-for-months-3f1204959a4c).*

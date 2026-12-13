---
layout: post
title: "This ML Pipeline Was Burning an Engineer’s Yearly Salary… Every Month"
date: 2026-03-14
categories: data-engineering
tags: []
series: \"Career Growth"
canonical_url: "https://medium.com/@think-data/this-ml-pipeline-was-burning-an-engineers-yearly-salary-every-month-18d0549514bf"
original_url: "https://medium.com/@think-data/this-ml-pipeline-was-burning-an-engineers-yearly-salary-every-month-18d0549514bf"
---

### This ML Pipeline Was Burning an Engineer’s Yearly Salary… Every Month

#### What I found inside a $200K/month Spark pipeline

When I first looked at the recommendation pipeline, one number immediately stood out:

**It was costing over $200,000 per month to run.**

captured from client report

The system generated product recommendations using large-scale behavioral data processed with **PySpark on Google Cloud Dataproc**.

> 🚀 Developers Are Landing $3K–$10K/Month Jobs Remote 🌍 + Onsite 🏢 Opportunities

> 🎯 Backend • Frontend • DevOps • Data Roles

> Only shortlisted candidates get access. **👉 Apply Now**

Everything technically worked. The jobs completed. The model produced results. Dashboards were updating.

But there was a serious problem.

**The pipeline took almost 16 hours to finish.**

That runtime alone suggested something was very wrong.

What I eventually discovered wasn’t one issue, but a chain of common Spark mistakes that quietly inflated both cost and runtime.

After several rounds of optimization — across infrastructure, Spark configuration, and data modeling — the results were dramatic:

- monthly cost dropped from **\~$200K to under $60K**
- runtime improved significantly
- cluster utilization increased

Here are the biggest problems I found and how fixing them transformed the system.

### The System Architecture

The recommendation system processed large user interaction datasets and generated recommendation features used by downstream models.

A simplified version of the architecture looked like this:

```
Raw Data
        ↓
GCS Storage
        ↓
Dataproc PySpark Jobs
        ↓
Warehouse Feature Tables
        ↓
Recommendation Models
```
At first glance the architecture looked reasonable.

The real problems were hiding inside the Spark jobs and infrastructure configuration.

### Problem 1: The Spark Cluster Was Massive but Poorly Utilized

The pipeline ran on **40** **n2-highmem-96** **machines**.

```
# BEFORE
spark.executor.cores = 64
spark.executor.memory = 396g
spark.driver.memory = 396g
spark.driver.cores = 64
spark.sql.shuffle.partitions = 40960
spark.default.parallelism = 40960
```
These are extremely powerful — and extremely expensive — instances. However, the bigger problem was how Spark was configured.

The setup assumed **one executor per VM**, which meant large portions of the available CPU resources were unused.

In other words: **We were paying for compute we weren’t using.**

### Fix

After analyzing executor utilization and Spark job behavior, I made several changes:

```
# AFTER
spark.executor.instances = 285
spark.executor.cores = 5
spark.executor.memory = 32g
spark.driver.cores = 32
spark.driver.memory = 96g
```
- downgraded instances to **n1-standard-96**
- enabled **Dataproc autoscaling (min 10 → max 20 workers)**
- tuned **executor instances per VM**
- optimized **memory overhead settings**
- adjusted **Spark parallelism settings**

Instead of running a single executor per VM, I configured multiple executors to better utilize CPU resources across each machine. Dynamic allocation allowed the cluster to scale executors automatically depending on workload demand instead of keeping a large, fixed cluster running. These changes dramatically improved compute utilization while reducing infrastructure cost.

### Problem 2: Inefficient PySpark Transformations

The Spark jobs themselves also had several performance issues. The Spark DAGs were unusually long and contained multiple shuffle-heavy stages.

The biggest issues included:

- no caching between expensive transformations
- no partitioning strategy during processing
- extremely large shuffle operations
- no checkpointing for long DAG chains

When I examined the **Spark History Server**, it was clear that several stages were acting as bottlenecks. Some transformations were repeatedly recomputing intermediate data.

### Fix

To improve execution efficiency, I:

- added **caching for frequently reused datasets**
- introduced **checkpointing for long transformation chains**
- restructured parts of the DAG to reduce redundant computation
- optimized join strategies where possible
- examined the spark plan and ensured filters are pushed down to the DB.

Another important improvement was enabling **dynamic executor scaling**.

```
spark.dynamicAllocation.enabled = true
spark.dynamicAllocation.minExecutors = 20
spark.dynamicAllocation.initialExecutors = 60
spark.dynamicAllocation.maxExecutors = 285
```
This allowed the cluster to:

- scale down when workloads were light
- scale up during heavy Spark stages

Instead of keeping hundreds of executors idle, the cluster **adapted automatically to workload demand**. These changes significantly simplified the execution plan.

### Problem 3: Warehouse Tables Were Not Optimized

Another major inefficiency appeared in the downstream warehouse tables.

The tables were not **partitioned or clustered**, which meant queries often scanned far more data than necessary.

Even relatively simple aggregations could end up processing entire tables. This created unnecessary data processing inside the Spark pipeline.

### Fix

I introduced a proper **partitioning strategy based on process timestamps and other clustering on most used columns**.

This allowed queries to read only the relevant data segments instead of scanning entire datasets.

The improvement in query performance was immediate.

### Problem 4: Excessive Shuffle Partitions

One of the most significant runtime issues came from shuffle configuration. The pipeline generated **thousands of shuffle partitions**, which introduced heavy overhead during aggregation and join stages.

```
# BEFORE
spark.sql.shuffle.partitions = 40960
spark.default.parallelism = 40960
```
This created **tens of thousands of small tasks**, dramatically increasing scheduling overhead

Large shuffle stages dramatically slowed down processing and increased cluster runtime. Combined with inefficient joins, this contributed heavily to the **16-hour pipeline runtime**.

### Fix

```
# AFTER
spark.sql.shuffle.partitions = 2850
spark.default.parallelism = 2850
```
This number was calculated based on:

- total cluster cores
- data volume
- average task runtime

Reducing shuffle partitions cut down **excessive scheduling overhead while maintaining parallelism.**

By tuning Spark shuffle parameters and restructuring several joins, I reduced shuffle overhead significantly. The optimized configuration also addressed memory management

```
spark.executor.memoryOverheadFactor = 0.20
spark.driver.memoryOverheadFactor = 0.20
```
Increasing memory overhead helped prevent:

- executor crashes
- out-of-memory errors
- shuffle failures

This improved **job stability during large joins and aggregations.** This resulted in faster stage execution and better resource utilization.

### What Actually Changed

The goal of this project wasn’t to build the fastest pipeline.

The recommendation system already worked, and the business team didn’t care whether the job finished in **12 hours or 6 hours**. What they cared about was **infrastructure cost**. At the time the pipeline was costing close to **$200K per month** to run.

After optimizing the cluster configuration, Spark execution plan, and data layout, the results looked like this:

```
| Metric                | Before                   | After                  |
| --------------------- | ------------------------ | ---------------------- |
| VM Type               | n2-highmem-96            | n1-standard-96         |
| Cluster Strategy      | Fixed cluster            | Autoscaling            |
| Executor Architecture | Few very large executors | Many smaller executors |
| Executor Cores        | 64 cores                 | 5 cores                |
| Executor Memory       | 396 GB                   | 32 GB                  |
| Driver Cores          | 64 cores                 | 32 cores               |
| Driver Memory         | 396 GB                   | 96 GB                  |
| Shuffle Partitions    | 40,960                   | ~2,850                 |
| Parallelism           | 40,960                   | ~2,850                 |
| Monthly Cost          | ~$200K                   | <$60K                  |
| Pipeline Runtime      | ~16 hrs                  | ~12 hrs                |
```
The runtime improvement was modest. But the infrastructure cost dropped by **more than 70%**. For this system, that was the only metric that mattered.

### The Reality of Production Systems

One interesting lesson from this project is that **optimization goals are rarely purely technical**.

In many production systems:

- speed is “good enough”
- correctness is already solved
- **cost becomes the primary concern**

In this case, reducing runtime further would have required significant redesign of the pipeline.

But the business team didn’t need a faster pipeline. They needed a **cheaper one**.

So, the optimization strategy focused on:

- improving cluster utilization
- reducing wasted compute
- eliminating unnecessary data scans

This approach delivered the biggest financial impact without changing the underlying models or pipeline logic.

### Lessons Learned

Large-scale Spark pipelines rarely fail because of algorithms, while tuning this pipeline, I learned that **Spark performance rarely improves by throwing larger machines at it**. In many cases, **smaller executors with better parallelism outperform massive executors**.

More often the real problems are:

- inefficient infrastructure usage
- poorly configured Spark clusters
- unnecessary data scans
- excessive shuffle operations
- unoptimized data models

Even small improvements in these areas can have enormous impact at scale. In this case, a series of infrastructure and pipeline optimizations reduced the system cost by **over 70%** in a span of 3 months.

### If You’re Running Large Spark Pipelines

It’s worth asking a few simple questions:

- Are your executors fully utilizing available CPUs?
- Are your warehouse tables partitioned correctly?
- Are you scanning more data than necessary?
- Are shuffle stages dominating runtime?

Answering these questions early can save a significant amount of compute cost — and prevent pipelines from turning into expensive bottlenecks.

***If you’re building data platforms, exploring analytics, or just love thinking about how data actually tells a story, feel free to follow or leave a clap 👏. It’s a small signal, but it helps me keep writing honest, example-driven content about data modeling, fact tables, dimensions, and the patterns that make analytics work.***

***Thanks for reading and for keeping curiosity alive ❤️.***

---

*Originally published on [Medium](https://medium.com/@think-data/this-ml-pipeline-was-burning-an-engineers-yearly-salary-every-month-18d0549514bf).*

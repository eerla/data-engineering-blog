---
layout: post
title: "Running Spark Is Not What It Used to Be: How Managed Platforms Changed Data Engineering"
date: 2026-11-24
categories: data-engineering
tags: ['data-engineering', 'data-analysis', 'cloud-computing', 'pyspark', 'spark']
canonical_url: "https://medium.com/beyond-localhost/running-spark-is-not-what-it-used-to-be-how-managed-platforms-changed-data-engineering-3f67c38f02ac?source=rss-46e741355efa------2"
original_url: "https://medium.com/beyond-localhost/running-spark-is-not-what-it-used-to-be-how-managed-platforms-changed-data-engineering-3f67c38f02ac?source=rss-46e741355efa------2"
---

Member-only story

# Running Spark Is Not What It Used to Be: How Managed Platforms Changed Data Engineering

*From managing YARN queues and tuning JVM memory to writing pipelines and letting the platform handle the infrastructure. Spark has become much easier to operate, but the hard engineering problems haven’t disappeared.*

When I started working with Spark in production, writing the PySpark code was often the easiest part of the job.

Getting the job to run reliably was a different story.

You had to worry about how many executors to allocate, how much memory each executor needed, how many cores to assign, and whether the cluster had enough resources to finish the job without running out of memory.

Then there was YARN. Queue capacity, executor allocation, failed containers, JVM garbage collection, shuffle failures. You could spend half a day investigating why a job that worked perfectly well with a smaller dataset suddenly started failing in production.

And when everything finally worked, you still had to make sure the cluster wasn’t sitting idle and wasting money.

I remember spending a good amount of engineering time on things that had very little to do with the actual data transformation.

That experience is quite different from how many teams work with Spark today.

Managed Spark platforms, better cloud infrastructure, improvements in Apache Spark itself, and lakehouse table formats have…

---

*Originally published on [Medium](https://medium.com/beyond-localhost/running-spark-is-not-what-it-used-to-be-how-managed-platforms-changed-data-engineering-3f67c38f02ac?source=rss-46e741355efa------2).*

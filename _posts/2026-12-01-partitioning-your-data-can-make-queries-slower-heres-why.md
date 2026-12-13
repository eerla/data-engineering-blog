---
layout: post
title: "Partitioning Your Data Can Make Queries Slower. Here’s Why."
date: 2026-12-01
categories: data-engineering
tags: ['data-engineering', 'partitioning', 'sql', 'python', 'pyspark']
canonical_url: "https://medium.com/beyond-localhost/partitioning-your-data-can-make-queries-slower-heres-why-92fb3e0552ef?source=rss-46e741355efa------2"
original_url: "https://medium.com/beyond-localhost/partitioning-your-data-can-make-queries-slower-heres-why-92fb3e0552ef?source=rss-46e741355efa------2"
---

Member-only story

# Partitioning Your Data Can Make Queries Slower. Here’s Why.

*Partition pruning, small files, metadata overhead, and the mistakes that turn a performance optimization into a production problem.*

Partitioning is one of the first things we think about when a data table starts getting large.

You have a few terabytes of events data. Queries usually filter by date. So you partition the table by date.

It sounds reasonable.

You expect the query engine to scan less data, retention to become easier, and old data to be cheaper to remove. All good reasons to partition a table. But then something unexpected happens.

A query that used to finish in a few minutes takes much longer. The table has hundreds or thousands of partitions, but the query still scans more data than expected. Sometimes the query spends a surprising amount of time planning before it even starts reading the actual data.

What went wrong?

The problem is that partitioning changes how data is organized. It doesn’t automatically make every query faster. The engine still needs to figure out which partitions to read, find the files inside them, and build an execution plan.

If the partition design doesn’t match how the data is queried, partitioning can introduce more work than it removes.

Let’s look at where that happens and what I would check before changing the table again.

---

*Originally published on [Medium](https://medium.com/beyond-localhost/partitioning-your-data-can-make-queries-slower-heres-why-92fb3e0552ef?source=rss-46e741355efa------2).*

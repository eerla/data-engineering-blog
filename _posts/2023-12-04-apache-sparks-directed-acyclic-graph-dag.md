---
layout: post
title: "Apache Spark’s Directed Acyclic Graph (DAG)"
date: 2023-12-04
categories: data-engineering
tags: []
series: \"PySpark Deep Dive"
canonical_url: "https://medium.com/@think-data/apache-sparks-directed-acyclic-graph-dag-f52e32e3945e"
original_url: "https://medium.com/@think-data/apache-sparks-directed-acyclic-graph-dag-f52e32e3945e"
---

### Apache Spark’s Directed Acyclic Graph (DAG)

In Apache Spark, a Directed Acyclic Graph (DAG) represents the logical execution plan of a computation. It’s a series of stages (each containing tasks) that detail the sequence of transformations and actions required to derive the final result from the input data.

#### Importance of a DAG:

The necessity for a DAG in Spark emerges due to Spark being a distributed computing framework, designed for operation across a cluster of machines. To proficiently execute Spark jobs across the cluster, it’s essential to break down these jobs into smaller, independent tasks capable of simultaneous execution across machines.

The DAG assumes a pivotal role in this process by outlining a logical execution plan for the job. It divides the job into a sequence of stages, each representing a set of tasks independent of one another. Tasks within each stage can be executed concurrently across machines.

This DAG functionality empowers Spark to undertake diverse optimizations like pipelining, task reordering, and the elimination of unnecessary operations. These optimizations serve to enhance the efficiency of job execution significantly.

By segmenting the job into smaller stages and tasks, Spark achieves parallel execution and distribution across a cluster of machines, thereby accelerating processing speed.

#### DAG Scheduler:

In Spark, the DAG Scheduler transforms RDD operations into a directed acyclic graph (DAG) of stages and tasks, allowing parallel execution across a cluster. It’s a critical component affecting job performance. Key concepts include stages (parallel execution units), tasks (work units on RDD partitions), and dependencies (determining task execution order).

Stages encompass tasks executed in parallel, categorized as shuffle (data exchange between nodes) or non-shuffle (no data exchange). Tasks represent the smallest parallel units on RDD partitions. Dependencies — narrow (single-to-single partition) and wide (single-to-multiple partitions) — dictate RDD relationships.

*For leveraging the DAG Scheduler:*

1\. Visualize the DAG: Use the Spark UI to visualize job stages and tasks, detecting bottlenecks or performance issues.

2\. Optimize the DAG: Employ techniques like pipelining, caching, and task reordering to enhance job performance.

3\. Debugging: Utilize the DAG Scheduler via the Spark UI to identify slow or failed stages, aiding in issue troubleshooting for Spark jobs.

#### DAG Creation:

1\. Transformation Operations: When you write Spark code, you define a series of transformations on RDDs (Resilient Distributed Datasets) or DataFrames/Datasets. Examples of transformations include *map, filter, groupBy, join*, etc.

```
# Example Python code
from pyspark.sql import SparkSession
spark = SparkSession.builder.appName("DAGExample").getOrCreate()
data = spark.read.csv("data.csv")  # Read data from a CSV file
result = data.filter(data["column"] > 10).groupBy("category").count()
```
2\. Lazy Evaluation: Spark uses lazy evaluation, meaning it doesn’t execute transformations immediately. Instead, it builds a DAG by keeping track of the transformations applied to the input data.

#### DAG Optimization:

1\. Logical Optimization: Spark applies logical optimizations on the DAG. It tries to fuse multiple consecutive transformations into a single stage to reduce overhead. For instance, if there are multiple filter operations, Spark might combine them into one for better performance.

2\. Physical Optimization: After logical optimizations, Spark optimizes the execution plan for better performance. It considers factors like data locality, shuffling, partitioning strategies, and resource availability.

#### DAG Execution:

1\. Action Triggering: When an action is called (e.g., \`collect()\`, \`count()\`), Spark triggers the execution. This action causes the DAG to be executed.

2\. Job and Stage Creation: Spark breaks the DAG into smaller units called stages. Each stage contains tasks that can be executed in parallel.

3\. Task Scheduling and Execution: Spark’s scheduler assigns tasks to individual executors across the cluster. Tasks within a stage can run concurrently whenever possible.

4\. Result Collection: The final results of the computation are collected back to the driver node (in the case of actions like \`collect()\`).

**Don’t Overlook This PySpark Foundation**

*In the realm of PySpark, a fundamental grasp of transformations and actions is paramount for proficient data…*medium.com

#### Fault Tolerance with DAG’s help:

Spark ensures fault tolerance through the DAG by using something called lineage. Lineage is like a history log that keeps track of the steps used to create a piece of data in Spark. If a part of the data gets lost because a computer stops working, Spark can use this lineage to recreate the lost part.

As the DAG gets created, Spark also builds up this lineage. If a computer fails and the data stored on it is lost, Spark can recompute that lost data using the lineage. It does this by redoing the steps that were used to create that data in the first place.

*To make sure it’s fault-tolerant, Spark uses two main ways:*

1\. RDD Persistence: It stores data in memory or on disk when marked as “persistent.” This helps if a computer stops working because Spark can rebuild the lost data from this saved data instead of starting all over again.

2\. Checkpointing: This method saves data to a stable place like HDFS regularly. If there’s a problem, Spark can recreate the data from the latest checkpoint and the lineage, reducing the need to redo everything from scratch.

Consider a simple example where you have a text file and you want to count the occurrences of each word:

```
from pyspark.sql import SparkSession
spark = SparkSession.builder.appName("WordCount").getOrCreate()
lines = spark.read.text("input.txt").rdd.map(lambda r: r[0])
words = lines.flatMap(lambda x: x.split(" "))
word_counts = words.map(lambda word: (word, 1)).reduceByKey(lambda a, b: a + b)
result = word_counts.collect()
```
In this example:

- *read.text()* reads a text file.

- *flatMap()* and *map()* are transformations.

- *reduceByKey()* is another transformation.

- *collect()* is an action that triggers the execution of the DAG.

Spark builds a DAG representing these transformations but doesn’t execute them until the action (*collect()*) is called. It optimizes the DAG by combining compatible transformations and executes the tasks in stages across the cluster, finally collecting the word counts back to the driver node.

This DAG-driven execution model in Spark allows for optimization, parallelism, fault tolerance, and efficient distributed computation on large datasets.

---

*Originally published on [Medium](https://medium.com/@think-data/apache-sparks-directed-acyclic-graph-dag-f52e32e3945e).*

---
layout: post
title: "FAQ’S on SparkSession:"
date: 2023-12-07
categories: data-engineering
tags: []
series: \"PySpark Deep Dive"
canonical_url: "https://medium.com/@think-data/faqs-on-sparksession-294b8f416ba8"
original_url: "https://medium.com/@think-data/faqs-on-sparksession-294b8f416ba8"
---

### FAQ’S on SparkSession:

**What is SparkSession in PySpark?**

SparkSession is the entry point to programming with Spark. It’s a unified interface for interacting with Spark functionality, allowing you to create DataFrames, perform SQL operations, and manage resources in Spark applications.

**What is the difference between SparkContext and SparkSession?**

SparkContext (\`sc\`) was the entry point to Spark before Spark 2.0, primarily used for RDD-based programming. SparkSession (\`spark\`) introduced in Spark 2.0 unifies various Spark APIs, including DataFrames, SQL, and Streaming. SparkSession internally encapsulates SparkContext.

**Why is SparkSession used in PySpark applications?**

SparkSession simplifies the interaction with Spark by providing a unified entry point for working with DataFrames, SQL queries, and other Spark functionalities. It manages the underlying SparkContext and enables better optimization and management of resources.

**How do I access the default SparkSession in PySpark?**

In interactive shells like PySpark, the default SparkSession is available as \`spark\` without needing to create it explicitly. However, in scripts or applications, you can create a new SparkSession using \`SparkSession.builder\` and assign it to a variable named \`spark\`.

**How to create SparkSession?**

SparkSession programmatically (in .py file) in PySpark is createed using the builder pattern method `builder()` as explained below. `getOrCreate()` method returns an already existing SparkSession; if not exist, it creates a new SparkSession. You can create a SparkSession in PySpark using the `SparkSession.builder` method, specifying the application name and additional configurations as needed, then calling `getOrCreate()` to either create a new session or get an existing one.

`spark = SparkSession.builder.master("local[1]").appName('SparkByExamples.com')` `.getOrCreate()`

**How many SparkSessions can I create?**

You can create as many `SparkSession` as you want in a Spark application using either `SparkSession.builder()` or `SparkSession.newSession()`. Many Spark session objects are required when you want to keep Spark tables (relational entities) logically separated.

**How to stop SparkSession?**

To stop `SparkSession` in Apache Spark, you can use the `stop()` method of the `SparkSession` object. If you have `spark` as a SparkSession object then call `spark.stop()` to stop the session. Calling a stop() is important to do when you’re finished with your Spark application. This ensures that resources are properly released and the Spark application terminates gracefully

**Do we need to stop SparkSession?**

It is recommended to end the Spark session after finishing the Spark job in order for the JVMs to close and free the resources.

**How do I know if my Spark session is active?**

To check if your SparkSession is active, you can use the `SparkSession` object’s `sparkContext` attribute and check its `isActive` property. If you have `spark` as a SparkSession object then call `spark.sparkContext.isActive`. This returns true if it is active otherwise false.

---

*Originally published on [Medium](https://medium.com/@think-data/faqs-on-sparksession-294b8f416ba8).*

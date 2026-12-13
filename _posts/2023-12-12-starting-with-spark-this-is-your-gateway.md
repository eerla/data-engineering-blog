---
layout: post
title: "Starting with Spark? This is your gateway!"
date: 2023-12-12
categories: data-engineering
tags: []
series: \"PySpark Deep Dive"
canonical_url: "https://medium.com/@think-data/starting-with-spark-this-is-your-gateway-fc0dab811f44"
original_url: "https://medium.com/@think-data/starting-with-spark-this-is-your-gateway-fc0dab811f44"
---

### Starting with Spark? This is your gateway!

In Spark 2.0 and later versions, SparkSession became the main gateway to work with data in PySpark, replacing the SparkContext as the entry point. It’s like the control center that helps you create and manage your data in Spark.

#### What is SparkSession?

Imagine SparkSession as the captain of your Spark journey. It’s introduced in version 2.0 and acts as the boss that oversees everything you do in PySpark. It allows you to create and manipulate your data using RDDs (Resilient Distributed Datasets) and DataFrames.

#### How to Create a SparkSession:

Creating a SparkSession is like summoning your boss. By default, in the PySpark interactive shell, a SparkSession object named `spark` is readily available for you to use. It's like having your boss waiting for your commands as soon as you start working in PySpark.

#### Creating SparkSession Programmatically:

If you’re working outside the PySpark shell or need to create a new SparkSession manually, you can do it programmatically using Python:

```
from pyspark.sql import SparkSession
# Create a SparkSession named 'my_session'
my_session = SparkSession.builder.appName("MyApp").getOrCreate()
```
Here, you’re making a new boss named `my_session` using the `SparkSession.builder` method. This boss is customized for your specific task (like working on an app named "MyApp").

#### Why SparkSession Matters:

SparkSession is your key to unlock the power of Spark. It helps you read data, process it, and perform various operations using RDDs or DataFrames. It’s the starting point for most of your interactions with Spark, allowing you to manage your data efficiently.

SparkSession also includes all the APIs available in different contexts –

- SparkContext,
- SQLContext,
- StreamingContext,
- HiveContext.

#### How many SparkSessions can you create in a PySpark application?

You can create as many `SparkSession` as you want in a PySpark application using either `SparkSession.builder()` or `SparkSession.newSession()`. Many Spark session objects are required when you wanted to keep PySpark tables (relational entities) logically separated.

### Create Another SparkSession

You can also create a new SparkSession using `newSession()` method. This uses the same app name, master as the existing session. Underlying SparkContext will be the same for both sessions as you can have only one context per PySpark application.

#### Get Existing SparkSession:

#### Spark Config:

you can configure various properties and settings for your SparkSession using the `config()` method. These configurations allow you to customize the behavior and performance of your Spark application

```
from pyspark.sql import SparkSession
# Create a SparkSession
spark = SparkSession.builder.appName("SparkConfigExample").getOrCreate()
# Set Spark configurations using config()
spark.config("spark.executor.memory", "4g")  # Set executor memory to 4GB
spark.config("spark.sql.shuffle.partitions", "8")  # Set number of shuffle partitions to 8
spark.config("spark.sql.catalogImplementation", "hive")  # Set catalog implementation to Hive
# Similarly
spark = SparkSession.builder \
      .master("local[1]") \
      .appName("SparkByExamples.com") \
      .config("spark.some.config.option", "config-value") \
      .getOrCreate()
```
#### Enable Hive connection:

To enable Hive support in Spark, you need to configure your SparkSession to use Hive’s metastore and execution engine. Hive support allows you to leverage Hive’s capabilities for managing metadata and executing HiveQL queries on your Spark application.

```
from pyspark.sql import SparkSession
# Create a SparkSession with Hive support
spark = SparkSession.builder \
    .appName("SparkWithHive") \
    .config("spark.sql.warehouse.dir", "/user/hive/warehouse") \
    .enableHiveSupport() \
    .getOrCreate()
# Enable Hive support by using enableHiveSupport()
# Your SparkSession is now configured with Hive support
# You can now use Hive features, access Hive tables, and execute Hive queries
# For example, listing Hive databases
spark.sql("SHOW DATABASES").show()
# Stop the SparkSession at the end of your application
spark.stop()
```
#### PySpark DataFrame:

SparkSession also provides several methods to create a Spark DataFrame and DataSet. The below example uses the `createDataFrame()` method which takes a list of data.

```
# Create DataFrame
df = spark.createDataFrame(
    [("Scala", 25000), ("Spark", 35000), ("PHP", 21000)])
df.show()
# Output
#+-----+-----+
#|   _1|   _2|
#+-----+-----+
#|Scala|25000|
#|Spark|35000|
#|  PHP|21000|
#+-----+-----+
```
#### Working with Spark SQL

Using SparkSession you can access PySpark/Spark SQL capabilities in PySpark. In order to use SQL features first, you need to create a temporary view in PySpark. Once you have a temporary view you can run any ANSI SQL queries using `spark.sql()` method.

```
# Spark SQL
df.createOrReplaceTempView("sample_table")
df2 = spark.sql("SELECT _1,_2 FROM sample_table")
df2.show()
```
PySpark SQL temporary views are session-scoped and will not be available if the session that creates it terminates. If you want to have a temporary view that is shared among all sessions and keep alive until the Spark application terminates, you can create a global temporary view using `createGlobalTempView()`

#### Get or Set config:

Spark Config can be on the fly in the application, or can retrieve the current spark config from the application.

```
# Set Config
spark.conf.set("spark.executor.memory", "5g")
# Get a Spark Config
partitions = spark.conf.get("spark.sql.shuffle.partitions")
```

---

*Originally published on [Medium](https://medium.com/@think-data/starting-with-spark-this-is-your-gateway-fc0dab811f44).*

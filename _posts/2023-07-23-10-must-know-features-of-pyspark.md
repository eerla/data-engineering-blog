---
layout: post
title: "10 Must know features of PySpark"
date: 2023-07-23
categories: data-engineering
tags: []
series: \"PySpark Deep Dive"
canonical_url: "https://medium.com/@think-data/10-must-know-features-of-pyspark-c62271bab93e"
original_url: "https://medium.com/@think-data/10-must-know-features-of-pyspark-c62271bab93e"
---

### 10 Must know features of PySpark

PySpark is a powerful framework for big data processing and analysis, particularly for distributed data processing using Apache Spark. Here are ten important topics in PySpark along with examples. And this should cover most utilized functionalities of Spark.

***SparkSession***: SparkSession is the entry point to any Spark functionality. It allows you to interact with Spark and run various Spark operations. It is a unified way to work with different data sources, perform distributed data processing, and run various Spark operations like creating DataFrames, executing SQL queries, and managing configurations.

The SparkSession object provides a single point of access to all Spark functionality and serves as a replacement for the older `SparkContext` and `SQLContext`. By combining both contexts into one unified interface, SparkSession simplifies the usage and management of Spark applications.

```
from pyspark.sql import SparkSession
# Create a SparkSession
spark = SparkSession.builder.appName("example").getOrCreate()
# Test SparkSession functionality
data = [(1, "Alice", 25), (2, "Bob", 30), (3, "Charlie", 22)]
df = spark.createDataFrame(data, ["id", "name", "age"])
df.show()
```
***DataFrames and Datasets:*** DataFrames are distributed collections of data organized into named columns. Datasets are strongly-typed, similar to DataFrames but with the advantage of compile-time type safety. DataFrame is similar to a table in a relational database or a spreadsheet, with the added advantage of being distributed across multiple nodes in a cluster. DataFrames are the primary data abstraction in PySpark and are designed to efficiently handle large-scale structured and semi-structured data. You can create a DataFrame from various data sources like RDDs, CSV files, JSON, Parquet, Hive tables, etc. DataFrames in PySpark support both structured and semi-structured data, making them versatile for various data processing tasks.

```
from pyspark.sql import SparkSession
# Create a SparkSession
spark = SparkSession.builder.appName("example").getOrCreate()
# Test DataFrames functionality
data = [(1, "Alice", 25), (2, "Bob", 30), (3, "Charlie", 22)]
df = spark.createDataFrame(data, ["id", "name", "age"])
df.show()
# Test Datasets functionality
from pyspark.sql import Row
rdd = spark.sparkContext.parallelize(data)
people_ds = rdd.map(lambda x: Row(id=x[0], name=x[1], age=int(x[2]))).toDF()
people_ds.show()
```
***Transformations and Actions:*** PySpark supports transformations (e.g., `filter`, `select`, `groupBy`, `map`, `join`, `withColumn`, `drop`, `orderBy`) to modify DataFrames/Datasets and actions (e.g., `show`, `count`, `collect`, `take`, `save`, `foreach`) to trigger computations.

*Transformations* are lazy, meaning they are not executed immediately. Instead, they build a lineage of operations to be executed later when an action is triggered. This lazy evaluation is a key feature of Spark and allows for optimization and efficiency.

*Actions* are operations that trigger the execution of all the previously defined transformations and return a value to the driver program or write data to an external storage system. When an action is called, Spark evaluates the lineage of transformations and computes the result.

```
from pyspark.sql import SparkSession
# Create a SparkSession
spark = SparkSession.builder.appName("example").getOrCreate()
# Test transformations and actions
data = [(1, "Alice", 25), (2, "Bob", 30), (3, "Charlie", 22)]
df = spark.createDataFrame(data, ["id", "name", "age"])
# Transformation: Filter people older than 25
filtered_df = df.filter(df.age > 25)
# Action: Show the result
filtered_df.show()
```
***Joins:*** PySpark allows joining DataFrames/Datasets together based on a specified condition.

```
from pyspark.sql import SparkSession
# Create a SparkSession
spark = SparkSession.builder.appName("example").getOrCreate()
# Test joins
data1 = [(1, "Alice"), (2, "Bob"), (3, "Charlie")]
data2 = [(1, 25), (2, 30), (4, 22)]
df1 = spark.createDataFrame(data1, ["id", "name"])
df2 = spark.createDataFrame(data2, ["id", "age"])
# Join df1 and df2 on "id" column
joined_df = df1.join(df2, on="id", how="inner")
# Show the result
joined_df.show()
```
***Aggregations:*** PySpark provides various aggregation functions like `sum`, `avg`, `min`, `max`etc., to summarize data. Aggregations are commonly used for statistical analysis, summarization, and generating reports from large datasets.

```
from pyspark.sql import SparkSession
from pyspark.sql import functions as F
# Create a SparkSession
spark = SparkSession.builder.appName("AggregationExample").getOrCreate()
# Sample data in the form of a Python list
data = [(1, "Alice", 100), (2, "Bob", 200), (3, "Charlie", 150)]
df = spark.createDataFrame(data, ["id", "name", "salary"])
# Aggregations
# Calculate the sum of the salary column
sum_salary = df.agg(F.sum("salary")).first()[0]
print("Sum of Salary:", sum_salary)
# Calculate the average salary
avg_salary = df.agg(F.avg("salary")).first()[0]
print("Average Salary:", avg_salary)
# Find the minimum and maximum salary
min_salary = df.agg(F.min("salary")).first()[0]
max_salary = df.agg(F.max("salary")).first()[0]
print("Min Salary:", min_salary)
print("Max Salary:", max_salary)
# Count the number of distinct names
distinct_names = df.agg(F.countDistinct("name")).first()[0]
print("Distinct Names Count:", distinct_names)
```
***User-Defined Functions (UDFs):*** PySpark allows you to define your custom functions and apply them to DataFrames/Datasets.

```
from pyspark.sql import SparkSession
from pyspark.sql import functions as F
# Create a SparkSession
spark = SparkSession.builder.appName("example").getOrCreate()
# Test User-Defined Function (UDF)
data = [(1, "Alice"), (2, "Bob"), (3, "Charlie")]
df = spark.createDataFrame(data, ["id", "name"])
# Define a UDF to add a prefix to the name
def add_prefix(name):
    return "Mr. " + name
# Register the UDF
spark.udf.register("add_prefix_udf", add_prefix)
# Apply the UDF to the DataFrame
df.withColumn("prefixed_name", F.expr("add_prefix_udf(name)")).show()
```
***Window Functions:*** Window functions allow you to perform calculations across a range of rows related to the current row.

```
from pyspark.sql import SparkSession
from pyspark.sql import Window
from pyspark.sql import functions as F
# Create a SparkSession
spark = SparkSession.builder.appName("example").getOrCreate()
# Test window functions
data = [(1, "Alice", 100), (2, "Bob", 200), (3, "Charlie", 150)]
df = spark.createDataFrame(data, ["id", "name", "salary"])
# Define a Window specification
window_spec = Window.orderBy(F.col("salary"))
# Calculate the rank based on salary
df.withColumn("rank", F.rank().over(window_spec)).show()
```
***Broadcast Joins:*** Broadcast joins are used when one of the DataFrames is small enough to fit in memory. It optimizes join performance by broadcasting the small DataFrame to all the nodes.

```
from pyspark.sql import SparkSession
from pyspark.sql import functions as F
# Create a SparkSession
spark = SparkSession.builder.appName("example").getOrCreate()
# Test broadcast joins
data1 = [(1, "Alice"), (2, "Bob"), (3, "Charlie")]
data2 = [(1, 25), (2, 30), (4, 22)]
df1 = spark.createDataFrame(data1, ["id", "name"])
df2 = spark.createDataFrame(data2, ["id", "age"])
# Broadcast join df1 and df2 on "id" column
joined_df = df1.join(F.broadcast(df2), on="id", how="inner")
# Show the result
joined_df.show()
```
***Caching:*** PySpark allows you to cache DataFrames/Datasets in memory to avoid redundant computations and improve performance.

*MEMORY\_ONLY*: This is the default caching level in PySpark. It caches the data in memory as deserialized Java objects. If the data does not fit in memory, Spark will automatically spill the excess partitions to disk.

MEMORY\_AND\_DISK: This caching level stores the data in memory as long as it fits, and spills the excess partitions to disk. This type of caching is useful when the DataFrame/RDD is larger than the available memory.

```
from pyspark.sql import SparkSession
# Create a SparkSession
spark = SparkSession.builder.appName("example").getOrCreate()
# Test caching
data = [(1, "Alice"), (2, "Bob"), (3, "Charlie")]
df = spark.createDataFrame(data, ["id", "name"])
# Cache the DataFrame - Default to Spark's internal memory
df.cache()
# Cache the DataFrame in memory and spill to disk if necessary
df.persist(storageLevel=pyspark.StorageLevel.MEMORY_AND_DISK)  
# Count the rows (trigger computation)
print("Row count:", df.count())
# Count again (should be faster since the DataFrame is cached)
print("Row count:", df.count())
```
*To release the cached data and free up memory, you can use the unpersist() method on the df.*

***Serialization and Compression:*** PySpark supports different serialization formats and compression techniques to optimize data storage, transfer and processing efficiency. They play a crucial role in handling large-scale distributed data, especially when dealing with big data workloads.

*Serialization* is the process of converting data into a format that can be easily stored, transmitted, or processed. In PySpark, serialization is crucial when data needs to be transferred between nodes in a cluster or written to external storage systems. By using efficient serialization formats, you can reduce data transfer overhead and improve overall performance.

*Compression* is the process of reducing the size of data to save storage space or speed up data transfer. In PySpark, you can compress data during storage or transfer to minimize the memory footprint and improve I/O performance.

```
from pyspark.sql import SparkSession
# Create a SparkSession with custom serialization and compression settings
spark = SparkSession.builder \
    .appName("example") \
    .config("spark.serializer", "org.apache.spark.serializer.KryoSerializer") \
    .config("spark.sql.inMemoryColumnarStorage.compressed", "true") \
    .config("spark.sql.inMemoryColumnarStorage.batchSize", "10000") \
    .getOrCreate()
# Your Spark operations here...
```
These examples cover a wide range of essential functionalities and features in PySpark. By exploring and experimenting with these topics, you can gain a solid understanding of PySpark’s capabilities for big data processing and analysis.

---

*Originally published on [Medium](https://medium.com/@think-data/10-must-know-features-of-pyspark-c62271bab93e).*

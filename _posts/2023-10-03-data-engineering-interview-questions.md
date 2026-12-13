---
layout: post
title: "Data Engineering Interview Questions:"
date: 2023-10-03
categories: data-engineering
tags: []
series: \"Career Growth"
canonical_url: "https://medium.com/@think-data/data-engineering-interview-questions-7f72650ae380"
original_url: "https://medium.com/@think-data/data-engineering-interview-questions-7f72650ae380"
---

### Data Engineering Interview Questions:

If you’re here, you already know we don’t need introductions. Let’s get right to it! Here are some questions I usually ask people in interviews.

*Q. Explain the differences between batch processing and real-time processing in the context of data engineering. When would you choose one over the other?*

A. *Batch processing involves processing a large volume of data at once, typically in scheduled or non-real-time intervals (e.g., daily, hourly). It’s well-suited for scenarios where data freshness is not critical, such as generating reports, batch ETL (Extract, Transform, Load) processes, and historical analysis.*

*Real-time processing involves processing data as soon as it becomes available. It’s used for scenarios requiring low-latency responses, like real-time analytics, fraud detection, and recommendation systems. It often relies on technologies like Apache Kafka, Apache Flink, or Apache Spark Streaming.*

*Q. Can you describe the Lambda Architecture and its role in handling both batch and real-time data processing?*

A. *The Lambda Architecture is a design pattern that combines batch and real-time data processing. It addresses the challenges of handling large-scale, real-time data by maintaining separate layers for batch and speed processing.*

- *Batch Layer: Stores and processes data in large, batch jobs, generating batch views or batch-serving layers.*
- *Speed Layer: Processes real-time data and serves views with low-latency.*
- *Serving Layer: Combines batch and real-time views to provide query results.*

*The Lambda Architecture ensures data consistency across both layers and enables handling both historical and real-time queries.*

*Q. Write a PySpark code snippet to read a JSON file from HDFS, perform a simple transformation, and then save the result back to HDFS. Explain the RDD and DataFrame APIs used in your code.*

```
from pyspark.sql import SparkSession
# Create a SparkSession
spark = SparkSession.builder.appName("JsonReadWrite").getOrCreate()
# Read a JSON file from HDFS
json_df = spark.read.json("hdfs://<HDFS-URL>/input.json")
# Perform a simple transformation (e.g., add 1 to age column)
transformed_df = json_df.withColumn("age", json_df["age"] + 1)
# Save the result back to HDFS
transformed_df.write.mode("overwrite").json("hdfs://<HDFS-URL>/output.json")
```
*This code reads a JSON file, increments the “age” column by 1, and writes the result back to HDFS. It uses the DataFrame API, which provides structured and optimized data processing capabilities.*

*Q. In PySpark, how do you handle missing data (null values) in a DataFrame? Provide examples of functions and techniques you would use.*

*A. To handle missing data (null values) in a DataFrame in PySpark, you can use functions like na.fill(), na.drop(), or na.replace().*

```
# Replace null values in a specific column with a default value
df = df.na.fill({"column_name": default_value})
# Drop rows with any null values
df = df.na.drop()
# Replace null values in all columns with default values
df = df.na.fill(default_value)
# Replace null values with values from another DataFrame
df = df.na.fill(other_df)
```
*Q. Describe the process of dimensional modeling for a data warehousing project. Include the concepts of fact tables, dimension tables, and star schema.*

A. *Dimensional modeling is a data modeling technique used in data warehousing. It involves designing databases for reporting and analysis purposes, emphasizing simplicity and ease of querying. Key concepts include:*

*Fact Table: Contains quantitative data (e.g., sales, revenue) and foreign keys to dimension tables.*

***Dimension Table:***

*Contains descriptive information (e.g., customer, product) and is joined with the fact table.*

***Star Schema:***

*A design where a fact table is surrounded by dimension tables. This simplifies queries and supports efficient aggregation.*

*Q. Write an SQL query to retrieve the total revenue by product category from a sales database with tables for orders and products. Assume the schema includes order\_date, product\_id, and order\_amount.*

```
SELECT p.category, SUM(o.order_amount) AS total_revenue
FROM orders o
JOIN products p ON o.product_id = p.product_id
GROUP BY p.category
```
*Q. Explain the purpose of Hadoop’s MapReduce and HDFS (Hadoop Distributed File System) in the context of big data processing.*

*A. MapReduce is a programming model and processing framework used for distributed processing of large datasets. It consists of a Mapper stage (to process and filter data) and a Reducer stage (to aggregate results). HDFS (Hadoop Distributed File System) is a distributed file storage system used by Hadoop for storing data across multiple nodes.*

*Q. What are the differences between Hadoop and Spark? When would you choose one over the other for processing large datasets?*

A. *Hadoop is well-suited for batch processing and processing large-scale data using MapReduce.*

*Spark is better for real-time and iterative processing due to in-memory computations and provides higher-level APIs (like PySpark) for data processing.*

*Choose Hadoop for scenarios where batch processing dominates, and Spark for scenarios where real-time or iterative processing is required*.

*Q. What is Apache Kafka, and how can it be used in a data streaming pipeline?*

A. *Apache Kafka is a distributed streaming platform used for building real-time data pipelines and streaming applications. It serves as a message broker that enables the collection, storage, and processing of real-time data streams.*

*Q. Can you provide an example of how you would use AWS Glue for data ETL (Extract, Transform, Load) in a cloud-based data pipeline?*

*A. AWS Glue is a fully managed ETL service that simplifies the process of extracting, transforming, and loading data. In a cloud-based data pipeline, you’d use Glue by creating ETL jobs. These jobs can connect to various data sources, perform transformations using Python or Scala code, and load the results into target data stores like Amazon S3 or Amazon Redshift.*

---

*Originally published on [Medium](https://medium.com/@think-data/data-engineering-interview-questions-7f72650ae380).*

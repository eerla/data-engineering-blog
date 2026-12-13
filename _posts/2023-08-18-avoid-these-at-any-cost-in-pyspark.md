---
layout: post
title: "Avoid these at any cost in PySpark:"
date: 2023-08-18
categories: data-engineering
tags: []
series: \"PySpark Deep Dive"
canonical_url: "https://medium.com/@think-data/avoid-these-at-any-cost-in-pyspark-13c55c98c95c"
original_url: "https://medium.com/@think-data/avoid-these-at-any-cost-in-pyspark-13c55c98c95c"
---

### **Avoid these at any cost in PySpark:**

As a Data Engineer, my day to day work life revolves around buildling robsut ETL and ELT applications using PySpark. A Robust data pipeline is a well-designed and reliable system for efficiently moving, transforming, and processing data from various sources to its destination while ensuring data quality, consistency, and accuracy. Such pipelines are crucial for modern data-driven applications and analytics.

I collaborate with and mentor junior engineers and recent graduates on my team. I’ve observed that while they can write code, they occasionally include unnecessary functions without a clear grasp of Spark’s actions and transformations. This often leads them to favor User-Defined Functions (UDFs) over Spark’s built-in functions and neglect the management of Spark’s in-memory cache. Although such shortcomings might not pose immediate issues for business logic, they significantly impede the application’s performance.

Lets look at such pitfalls and understand how to avoid them while writing your next PySpark Application and ensure efficient and effective code:

**Collecting Large Data Locally:** Avoid using the ***collect()*** function on large datasets, as it brings all data to the driver node, potentially causing memory issues. Instead, use actions like `show()` or `take()` to display a sample of data.

```
# Avoid this
data = df.collect()
# Use this
df.show()
```
*Collect() is an action in Spark which triggers a Spark job. More about actions and transformations in upcoming stories.*

**Using UDFs Excessively:** While User-Defined Functions (UDFs) can be powerful, using them excessively can impact performance. Prefer using built-in Spark functions whenever possible.

```
# Avoid this
from pyspark.sql.functions import udf
from pyspark.sql.types import IntegerType
square_udf = udf(lambda x: x*x, IntegerType())
df.withColumn("squared_value", square_udf("value"))
# Use this
from pyspark.sql.functions import col
df.withColumn("squared_value", col("value") * col("value"))
```
**Using Global Variables:** Avoid using global variables in your PySpark code, as they can lead to unexpected behavior due to distributed processing.

**Not Caching or Persisting Data:** Failing to cache or persist intermediate data when it’s reused in multiple transformations can lead to redundant computations. Make use of ***cache()*** or ***persist()*** to store the dataframe in Spark’s in-memory for faster retrieval. Read more about Cache and Persist here.

**Overlooking Data Skew**: Data skew can cause performance issues. Be mindful of skewed data distribution when using functions like joins or aggregations. Be mindful about the cross joins.

**Choosing Wrong Data Formats**: Select appropriate data formats for storage and serialization. Parquet and ORC are usually better choices than plain text formats for optimized performance.

**Using Limited Resources:** Ensure that you allocate sufficient resources (CPU, memory, etc.) to your Spark application, considering the size of your data and the complexity of transformations.

**Neglecting Partitioning:** Incorrect partitioning of data can result in inefficient data distribution. Choose appropriate partitioning columns when reading data. With proper partitioning and filtering columns in place, Spark can push the filters down to database. Read more about Predicate Push Down functionality here.

**Running Long Chains of Actions:** Running long chains of Spark actions can lead to unnecessary recomputation. Prefer to build a logical plan and execute multiple transformations together. Break the Spark DAG lineage to boost applicatoin performance.

```
# Avoid this
result = df.filter(col("age") > 18).groupBy("gender").agg({"salary": "avg"}).filter(col("avg(salary)") > 50000)
# Use this
filtered_df = df.filter(col("age") > 18)
grouped_df = filtered_df.groupBy("gender").agg({"salary": "avg"})
result = grouped_df.filter(col("avg(salary)") > 50000)
```
**Ignoring Cluster Configuration:** Ignoring the cluster configuration and default settings can lead to suboptimal performance. Adjust Spark configurations based on the characteristics of your cluster and workload.

**Not Monitoring and Optimizing:** Regularly monitor your Spark application’s performance using tools like Spark UI. Profile and optimize your code to identify and address performance bottlenecks.

**Not Handling Errors Properly:** Neglecting to handle errors and exceptions in your code can lead to unexpected crashes. Implement proper error handling and logging.

By being mindful of these pitfalls, you can write more efficient, scalable, and maintainable PySpark applications.

---

*Originally published on [Medium](https://medium.com/@think-data/avoid-these-at-any-cost-in-pyspark-13c55c98c95c).*

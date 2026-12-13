---
layout: post
title: "Master PySpark Transformations: Solve Real-World Data Challenges with Ease!"
date: 2025-03-07
categories: data-engineering
tags: []
series: \"PySpark Deep Dive"
canonical_url: "https://medium.com/@think-data/master-pyspark-transformations-solve-real-world-data-challenges-with-ease-ad0b8deb7fa6"
original_url: "https://medium.com/@think-data/master-pyspark-transformations-solve-real-world-data-challenges-with-ease-ad0b8deb7fa6"
---

## Master PySpark Transformations: Solve Real-World Data Challenges with Ease!

Handling large-scale e-commerce transaction data in PySpark isn’t just about writing basic transformations — it’s about tackling nested JSONs, deduplication, missing data, and performance optimizations while keeping everything scalable and fault-tolerant.

Imagine you’re in a Senior Data Engineer interview, and the interviewer throws this at you:

“How would you efficiently process billions of raw transactions while handling nested JSON, deduplication, missing values, and user behavior aggregation — all without bringing Spark to its knees?”

Sounds intense? Don’t worry — I’ve got you covered. Let’s break it down step by step.

💡 The Challenge: A Complex PySpark Data Transformation Problem

You’re given an e-commerce transaction dataset stored in a distributed data lake (Parquet on S3). Your mission:

1️⃣ Extract and normalize JSON fields from a nested column (event\_data)

2️⃣ Deduplicate transactions while keeping the latest record based on a timestamp

3️⃣ Handle missing & corrupt records:

• Drop completely empty rows

• Fill missing numeric values with the median

• Fill missing categorical values with the most frequent category

4️⃣ Aggregate user behavior:

• Compute the total purchase amount per user

• Find the top 3 most frequently bought product categories per user

5️⃣ Optimize performance to handle data skew and minimize shuffle

**📝 Sample Dataset Schema**

```
root
 | -  transaction_id: string (nullable = false)
 | -  user_id: string (nullable = true)
 | -  event_data: string (nullable = true) # JSON column (nested)
 | -  product_category: string (nullable = true)
 | -  amount: double (nullable = true)
 | -  event_timestamp: timestamp (nullable = true)
```
**Example event\_data JSON:**

```
{
  "product_id": "A123",
  "payment_method": "credit_card",
  "discount_applied": 5.0,
  "shipping_address": {
  "city": "New York",
  "zip": "10001"
  }
}
```
**🔥 Step 1:** *Extract and Normalize JSON Fields (Without Slowing Down Spark)*

Instead of using expensive UDFs, we use ***from\_json()*** to efficiently extract fields:

```
from pyspark.sql.functions import from_json, col
from pyspark.sql.types import StructType, StructField, StringType, DoubleType, MapType
event_schema = StructType([
  StructField("product_id", StringType(), True),
  StructField("payment_method", StringType(), True),
  StructField("discount_applied", DoubleType(), True),
  StructField("shipping_address", MapType(StringType(), StringType()), True)
])
df = df.withColumn("event_data", from_json(col("event_data"), event_schema)) \
  .withColumn("product_id", col("event_data.product_id")) \
  .withColumn("payment_method", col("event_data.payment_method")) \
  .withColumn("discount_applied", col("event_data.discount_applied")) \
  .withColumn("shipping_city", col("event_data.shipping_address")["city"]) \
  .drop("event_data")
```
✅ Why This Works:

• No Python UDFs → Avoids performance bottlenecks

• Extracts only needed fields → Keeps memory usage low

**🔥 Step 2: *Deduplicate Transactions (Without Costly distinct())***

*Problem*: Using *.dropDuplicates()* will cause a full shuffle, which is slow and inefficient.

✅ Better Approach: Use Window Functions to Keep the Latest Transaction

```
from pyspark.sql.window import Window
from pyspark.sql.functions import row_number
window_spec = Window.partitionBy("transaction_id").orderBy(col("event_timestamp").desc())
df = df.withColumn("row_num", row_number().over(window_spec)) \
  .filter(col("row_num") == 1) \
  .drop("row_num")
```
✅ Why This Works:

• Instead of shuffling all data, each partition handles its duplicates independently.

• Keeps only the latest record per transaction, avoiding unnecessary processing.

**Stop Using dropDuplicates()! Here’s the Right Way to Remove Duplicates in PySpark**

*Handling large-scale data efficiently is a critical skill for any Senior Data Engineer, especially when working with…*medium.com

**🔥 Step 3: *Handling Missing & Corrupt Data***

- Drop Completely Empty Rows

`df = df.dropna(how="all")`
- Fill Missing Numeric Values with the Median

```
from pyspark.sql.functions import expr
median_amount = df.approxQuantile("amount", [0.5], 0.05)[0]
df = df.fillna({"amount": median_amount})
```
- Fill Missing Categorical Values with the Most Frequent Category

```
from pyspark.sql.functions import mode
mode_category = df.groupBy() \
                    .agg(mode(col("product_category")).alias("mode")) \
                    .collect()[0]["mode"]
df = df.fillna({"product_category": mode_category})
```
✅ Why This Works:

• Median for numeric columns avoids extreme outliers (better than mean).

• Most frequent category (mode) for categorical values prevents skewing user behavior analysis.

**🔥 Step 4:** *Aggregate User Behavior Without Killing Spark*

Total Purchase Amount Per User

```
user_spend_df = df.groupBy("user_id") \
                  .agg(expr("sum(amount)").alias("total_spent"))
```
Top 3 Most Frequently Purchased Categories Per User

```
from pyspark.sql.functions import count
category_window = Window.partitionBy("user_id").orderBy(col("category_count").desc())
top_categories_df = df.groupBy("user_id", "product_category") \
        .agg(count("*").alias("category_count")) \
        .withColumn("rank", row_number().over(category_window)) \
        .filter(col("rank") <= 3) \
        .groupby("user_id") \
        .agg(expr("collect_list(product_category)").alias("top_3_categories"))
```
✅ Why This Works:

• Uses window functions instead of expensive *groupBy().collect\_list()*, reducing shuffle.

• The ranking approach keeps only the top 3 instead of materializing all records.

**🔥 Step 5:** *Optimize Performance for Large-Scale Data*

**Problem**: Aggregations cause expensive shuffle operations, especially with large user datasets.

✅ **Solution**: Pre-Partition Data by user\_id before aggregations.

`df = df.repartition(100, "user_id")`
✅ Why This Works:

• Keeps all transactions for the same user in the same partition, reducing cross-node shuffling.

**Tune your Spark!**

*Spark tuning involves finely adjusting Apache Spark to maximize its efficiency and effectiveness for specific…*medium.com

**🔥 Final Step: *Save the Processed Data Efficiently***

```
final_df = user_spend_df.join(top_categories_df, "user_id", "left")
final_df.write.mode("overwrite").parquet("s3://ecommerce-data/processed/")
```
✅ Why This Works:

• Parquet format ensures fast reads & writes.

• Joining after aggregation instead of before avoids unnecessary shuffles.

---

*Originally published on [Medium](https://medium.com/@think-data/master-pyspark-transformations-solve-real-world-data-challenges-with-ease-ad0b8deb7fa6).*

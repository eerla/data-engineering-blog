---
layout: post
title: "🔥 PySpark 3.5.4: The Must-Know Features That Will Supercharge Your Data Processing 🚀"
date: 2025-02-22
categories: data-engineering
tags: []
series: \"PySpark Deep Dive"
canonical_url: "https://medium.com/@think-data/pyspark-3-5-4-the-must-know-features-that-will-supercharge-your-data-processing-b0e89c88c853"
original_url: "https://medium.com/@think-data/pyspark-3-5-4-the-must-know-features-that-will-supercharge-your-data-processing-b0e89c88c853"
---

## 🔥 PySpark 3.5.4: The Must-Know Features That Will Supercharge Your Data Processing 🚀

PySpark just got a major upgrade with version 3.5.4, and trust me — you don’t want to miss these game-changing features! Whether you’re a data engineer, data scientist, or ML practitioner, these updates will supercharge your workflows, boost performance, and make your life easier.

Let’s break down the coolest features with real-world examples so you can start using them right away! 👇

**1️⃣ Spark Connect: Remote Spark Access Like Never Before 🌍**

🚀 What’s the Big Deal?

Imagine running Spark jobs from anywhere — your laptop, Jupyter notebook, or even a lightweight web app — without needing a heavyweight Spark installation. Spark Connect makes this possible by introducing a decoupled client-server architecture, allowing you to connect remotely to a Spark cluster.

💡 Why It’s Cool:

✅ Connect to a remote Spark cluster without heavy local installations.

✅ Perfect for cloud-based development and lightweight applications.

✅ Improves stability by separating the client from execution.

🛠 Example: Connecting to a Remote Spark Cluster

```
from pyspark.sql import SparkSession
# Connect to a remote Spark cluster using Spark Connect
spark = SparkSession.builder.remote("sc://my-spark-cluster:15002").getOrCreate()
# Verify the connection
df = spark.range(10)
df.show()
```
🚀 Now, your local machine doesn’t need a full Spark setup — just connect and go!

**2️⃣ Arrow-Optimized Python UDFs: 🚀 Up to 1.9x Faster Execution!**

🐍 Why Should You Care?

PySpark 3.5.4 supercharges Python UDFs by using Apache Arrow’s columnar data format. This means way faster execution 🚀 because Arrow enables efficient data exchange between JVM and Python.

🔥 Real Performance Boost:

✅ Vectorized computations = 🚀 Faster execution.

✅ Less serialization overhead between Python and Spark.

✅ Perfect for large-scale data processing!

🛠 Example: Supercharged Pandas UDF with Arrow

```
import pandas as pd
import pyspark.sql.functions as F
from pyspark.sql.types import DoubleType
from pyspark.sql.functions import col, pandas_udf
# Define an Arrow-optimized Pandas UDF
@pandas_udf(DoubleType()) # Arrow optimization enabled
def multiply_by_two(pandas_series: pd.Series) -> pd.Series:
    return pandas_series * 2
# Sample DataFrame
df = spark.createDataFrame([(1, 2.0), (2, 3.0), (3, 4.0)], ["id", "value"])
# Apply the UDF
df = df.withColumn("value_doubled", multiply_by_two(col("value")))
df.show()
```
🚀 Say goodbye to sluggish Python UDFs! 🎯

**3️⃣ Python UDTFs: Generate Multiple Rows from a Single Input! 🤯**

📊 What’s New?

User-Defined Table Functions (UDTFs) let you return multiple rows from a single function call. This is super useful when working with nested data, hierarchical structures, or complex transformations.

⚡ Why You’ll Love It:

✅ More powerful than traditional UDFs.

✅ Efficiently expand nested structures.

✅ Works seamlessly in SQL & DataFrames!

🛠 Example: Exploding Numbers from a Single Input

```
from pyspark.sql.functions import explode
from pyspark.sql.udtf import udtf
# Define a UDTF that generates numbers from 0 to n-1
@udtf(returnType="num: int")
def generate_numbers(n: int):
  for i in range(n):
    yield (i,)
# Create a DataFrame
df = spark.createDataFrame([(3,), (5,), (2,)], ["n"])
# Apply the UDTF
df = df.select(explode(generate_numbers("n")).alias("generated_num"))
df.show()
```
🔥 UDTFs make your data transformations smoother and more powerful than ever!

**4️⃣ Enhanced SQL Features: Write Cleaner Queries! 😍**

🔹 What’s New?

PySpark 3.5.4 enhances SQL capabilities with:

✅ GROUP BY ALL: No need to repeat column names in GROUP BY!

✅ Parameterized Queries: Improves security & reusability.

✅ 150+ new SQL functions 🤯

🛠 Example 1: GROUP BY ALL (Less Code, More Clarity!)

```
SELECT category, SUM(sales) 
FROM sales_data 
GROUP BY ALL
```
🛠 Example 2: Secure Parameterized Query

```
query = "SELECT * FROM sales_data WHERE category = ?"
param = ("Electronics",)
df_filtered = spark.sql(query, param)
df_filtered.show()
```
🚀 SQL just got a major upgrade!

**5️⃣ Python Arbitrary Stateful Processing: Keep Track of Streaming Data! ⏳**

⚡ Why It’s a Game Changer?

Now, you can maintain arbitrary state in streaming queries. This is huge for real-time event-driven architectures, anomaly detection, and aggregations!

🛠 Example: Maintaining Maximum Temperature Per Device

```
from pyspark.sql.streaming.state import GroupState
def update_state(device_id, readings, state: GroupState):
  previous_max = state.get if state.exists else float("-inf")
  new_max = max([previous_max] + [r.temperature for r in readings])
  state.update(new_max)
  return [(device_id, new_max)]
```
🔥 No more losing valuable real-time insights!

**6️⃣ TorchDistributor: Run PyTorch on Spark! 🤖**

Deep learning + Spark? Yes, please! 🙌

Now, you can train PyTorch models at scale using Spark’s distributed computing power.

🛠 Example: Distributed PyTorch Training on Spark

```
from pyspark.ml.torch.distributor import TorchDistributor
def train_model():
  import torch
  model = torch.nn.Linear(10, 1)
  optimizer = torch.optim.SGD(model.parameters(), lr=0.01)
  return model.state_dict()
# Train on multiple nodes
distributor = TorchDistributor(num_processes=4, local_mode=True)
model_params = distributor.run(train_model)
```
🚀 Scalable deep learning, now easier than ever!

**7️⃣ New Testing API: Effortless DataFrame Testing! 🛠**

No more struggling with testing PySpark applications! The new testing API makes it super easy to compare DataFrames.

🛠 Example: Assert DataFrame Equality

```
from pyspark.testing import assertDataFrameEqual
assertDataFrameEqual(df1, df2) # ✅ No error means they match!
```
🎯 Write cleaner, more reliable tests for your PySpark apps!

**8️⃣ English SDK for Apache Spark: Write Queries in Plain English! 🗣️**

Ever wished you could just talk to Spark instead of writing SQL? Now you can! 🎉

🛠 Example: Running a Query in Plain English

```
from pyspark.sql import EnglishSDK
sdk = EnglishSDK(spark)
query = "Show me the top 5 products by sales"
sdk.sql(query).show()
```
💡 Democratizing data analytics, one query at a time!

🎯 Final Thoughts: PySpark 3.5.4 is a Massive Upgrade!

🔥 Whether you’re working with big data, machine learning, real-time analytics, or SQL, PySpark 3.5.4 has something game-changing for you. 🚀

👉 Which feature excites you the most? Drop a comment below! 💬🔥

---

*Originally published on [Medium](https://medium.com/@think-data/pyspark-3-5-4-the-must-know-features-that-will-supercharge-your-data-processing-b0e89c88c853).*

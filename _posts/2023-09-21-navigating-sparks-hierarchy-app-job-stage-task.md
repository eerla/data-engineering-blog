---
layout: post
title: "Navigating Spark’s Hierarchy: App, Job, Stage, Task"
date: 2023-09-21
categories: data-engineering
tags: []
series: \"PySpark Deep Dive"
canonical_url: "https://medium.com/@think-data/navigating-sparks-hierarchy-app-job-stage-task-16fcff8c4218"
original_url: "https://medium.com/@think-data/navigating-sparks-hierarchy-app-job-stage-task-16fcff8c4218"
---

### Navigating Spark’s Hierarchy: App, Job, Stage, Task

Apache Spark is a powerful and versatile open-source distributed computing framework widely used for big data processing. To harness its full potential, it’s essential to grasp the fundamental building blocks that govern its execution and parallel processing capabilities. In this article, we will unravel the core concepts of Spark applications, jobs, stages, and tasks.

*Think of Spark as a conductor of an intricate orchestra, where each component plays a distinct role, harmonizing to perform data processing symphonies. At the highest level, Spark applications guide the overall workflow. Within these applications, Spark jobs define the major computational tasks. These jobs are further broken down into stages, akin to the acts of a play, enabling parallel processing. Finally, at the granular level, Spark tasks represent the smallest units of work, orchestrating the execution of transformations on individual data partitions.*

Let’s embark on a journey through the inner workings of Spark, as we demystify these essential elements, providing you with a clearer understanding of how Spark processes your data efficiently and swiftly.

*The Spark UI provides a visual representation of how your Spark application’s work is divided into jobs, stages, and tasks, helping you monitor its progress and performance.*

An **Application** in Spark represents your entire Spark program, which may consist of multiple jobs. It’s the highest-level unit of work.

— In the Spark UI, when you access the UI for a specific Spark application, you’ll see information related to that application, such as its name, ID, duration, and status.

A **Job** in Spark represents a high-level computation task that you’ve submitted. It typically corresponds to a Spark action, like *count*, *saveAsTextFile*, or *collect*, that triggers the execution of transformations.

— In the Spark UI, when you go to the “Jobs” tab, you’ll see a list of jobs associated with the application. You can click on a job to view details such as its stages and associated tasks.

A **Stage** is a logical division within a job. It represents a set of transformations that can be executed together, taking advantage of data locality and parallelism. Stages are created based on the shuffling of data between partitions.

— In the Spark UI, when you click on a specific job, you’ll see the list of stages associated with that job. Each stage will have information about its status, input data, and output data, as well as details on tasks.

A **Task** is the smallest unit of work in Spark and corresponds to the execution of an operation on a single partition of data. Tasks run in parallel across multiple worker nodes.

— In the Spark UI, when you view details for a stage within a job, you’ll see a list of tasks for that stage. Each task will show its status, start time, and duration. You can often drill down further to see details about individual tasks.

*Here’s an example scenario:*

Suppose you have a Spark application that reads a large dataset, performs some data cleansing, and then calculates the average of a numeric column.

```
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, upper, when
# Initialize a Spark session
spark = SparkSession.builder.appName("MultiStagePySpark").getOrCreate()
# Stage 1: Read data from a CSV file
input_file = "input.csv"
df = spark.read.csv(input_file, header=True, inferSchema=True)
# Stage 2: Data transformation
# For demonstration purposes, we'll convert a column to uppercase and add a new column based on a condition.
df_transformed = df.withColumn("Name_Upper", upper(col("Name")))
df_transformed = df_transformed.withColumn("Is_Adult", when(col("Age") >= 18, "Yes").otherwise("No"))
# Stage 3: Perform some further transformations if needed
# Example: Calculate the average age of adults
average_age_adults = df_transformed.filter(col("Is_Adult") == "Yes").agg({"Age": "avg"}).collect()[0][0]
print(f"Average age of adults: {average_age_adults}")
# Stage 4: Write the transformed data to a CSV file
output_file = "output.csv"
df_transformed.write.csv(output_file, mode="overwrite", header=True)
```
This program has five stages:

1. Reading data from a CSV file.
2. Performing data transformation by adding columns.
3. Optionally, performing additional transformations (calculating the average age of adults).
4. Writing the transformed data to another CSV file.

In the provided code, there is one main ***job***, which encompasses all the stages. Stages are created when there is a need to shuffle data between partitions or when there’s a change in the type of operation being performed. In this code, we can identify stages as below:

*Stage 1: Reading Data (Input Stage):*

This stage reads the data from the “input.csv” file. It’s a single stage as there is no shuffling or complex operation involved in reading the CSV file. This stage is represented by the line:

`df = spark.read.csv(input_file, header=True, inferSchema=True)`
***Stage 2: Data Transformation (Transformation Stage):***
This stage involves transforming the DataFrame by adding new columns based on conditions. There are no shuffling operations in this stage, so it’s a single stage as well. This stage is represented by the lines:

```
df_transformed = df.withColumn("Name_Upper", upper(col("Name")))
df_transformed = df_transformed.withColumn("Is_Adult", when(col("Age") >= 18, "Yes").otherwise("No"))
```
*Stage 3: Average Calculation:*

When the *collect()* action is invoked, the transformations mentioned earlier commence their actual execution.

`average_age_adults = df_transformed.filter(col("Is_Adult") == "Yes").agg({"Age": "avg"}).collect()[0][0]`
*Stage 4: Writing the data*

During this stage, the transformed data is subsequently written to the *output\_file*.

`df_transformed.write.csv(output_file, mode="overwrite", header=True)`
The number of tasks within a stage depends on the number of partitions in the data. For reading and writing the CSV file, the number of tasks is determined by the number of partitions in the DataFrame. The exact number of tasks can vary depending on your Spark cluster’s configuration. Similarly, for the data transformation stage, the number of tasks is determined by the number of partitions in the DataFrame.

*In the Spark UI:*

**Application:** You would select your application from the Spark UI dashboard, and it would show you high-level information about the application’s progress, such as its duration and status.

**Job**: When you click on the “Jobs” tab, you would see a list of jobs associated with your application. One of these jobs would represent the calculation of the average.

**Stage:** When you select that specific job, it would show you the stages it consists of. You might see stages for reading data, data cleansing transformations, and the final calculation of the average.

**Task:** For each stage, you’d see a list of tasks that are responsible for processing data partitions in parallel. For example, in the data cleansing stage, you’d see tasks processing different partitions of data.

---

*Originally published on [Medium](https://medium.com/@think-data/navigating-sparks-hierarchy-app-job-stage-task-16fcff8c4218).*

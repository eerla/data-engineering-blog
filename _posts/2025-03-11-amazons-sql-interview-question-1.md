---
layout: post
title: "Amazon’s SQL Interview Question -1"
date: 2025-03-11
categories: data-engineering
tags: []
canonical_url: "https://medium.com/@think-data/amazons-sql-question-1-f673b276f1cd"
original_url: "https://medium.com/@think-data/amazons-sql-question-1-f673b276f1cd"
---

### Amazon’s SQL Interview Question -1

#### — Can You Crack It?

SQL skills are a must-have for data professionals, and tech giants like Amazon love testing candidates with real-world data challenges. If you’re preparing for interviews or simply looking to sharpen your SQL expertise, you’re in the right place!

Welcome to my new series, where I’ll break down **Amazon’s most frequently asked SQL questions**, walking you through problem statements, solutions, and key takeaways. Each post will tackle a unique SQL challenge — helping you think like a data pro and write efficient, optimized queries.

In this first installment, we’ll dive into a classic problem: **finding the top two highest-grossing products in each category for 2022.** Ready to level up your SQL game? Let’s get started! 💡🔥

### Problem Statement

You are given a table, `product_spend`, that tracks Amazon customers' spending on different products across various categories. Your task is to write an SQL query that identifies the top two highest-grossing products within each category for the year **2022**. The output should include the `category`, `product`, and `total_spend`.

### Table Schema

**product\_spend Table:**

```
------------------------------------
| Column Name          | Data Type |  
|----------------------|-----------|  
| **category**         | STRING    |  
| **product**          | STRING    |  
| **user_id**          | INTEGER   |  
| **spend**            | DECIMAL   |  
| **transaction_date** | TIMESTAMP |  
------------------------------------
```
### Example Input Data

```
----------------------------------------------------------------------------
| category   | product          | user_id | spend  | transaction_date       |  
|------------|------------------|---------|--------|------------------------|  
| appliance  | refrigerator     | 165     | 246.00 | 2021-12-26 12:00:00    |  
| appliance  | refrigerator     | 123     | 299.99 | 2022-03-02 12:00:00    |  
| appliance  | washing machine  | 123     | 219.80 | 2022-03-02 12:00:00    |  
| electronics| vacuum           | 178     | 152.00 | 2022-04-05 12:00:00    |  
| electronics| wireless headset | 156     | 249.90 | 2022-07-08 12:00:00    |  
| electronics| vacuum           | 145     | 189.00 | 2022-07-15 12:00:00    |  
----------------------------------------------------------------------------
```
### Expected Output

```
-----------------------------------------------
| category   | product          | total_spend |  
|------------|----------------- |-------------|  
| appliance  | refrigerator     | 299.99      |  
| appliance  | washing machine  | 219.80      |  
| electronics| vacuum           | 341.00      |  
| electronics| wireless headset | 249.90      |  
-----------------------------------------------
```
To solve this problem, we need to:

1. Filter out transactions that occurred in **2022**.
2. Compute the total spending per product within each category.
3. Rank the products within each category based on total spending.
4. Select the top two highest-grossing products per category.

### SQL Query:

```
WITH category_product_spend AS (
    SELECT
        category,
        product,
        SUM(spend) AS total_spend
    FROM product_spend
    WHERE EXTRACT(YEAR FROM transaction_date) = 2022
    GROUP BY category, product
),
ranked_products AS (
    SELECT
        category,
        product,
        total_spend,
        RANK() OVER (PARTITION BY category ORDER BY total_spend DESC) AS rank
    FROM category_product_spend
)
SELECT
    category,
    product,
    total_spend
FROM ranked_products
WHERE rank <= 2;
```
### Explanation

1. **Filtering Data for 2022:**

We use `EXTRACT(YEAR FROM transaction_date) = 2022` to ensure only relevant transactions are considered.

**2. Summing Spend Per Product:**

The `SUM(spend)` function aggregates the total amount spent on each product within a category.

**3. Ranking Products Within Each Category:**

The `RANK() OVER (PARTITION BY category ORDER BY total_spend DESC)` assigns a rank to each product within a category based on total spend.

**4. Selecting the Top 2 Products Per Category:**

The `WHERE rank <= 2` filters out only the top two highest-grossing products for each category.

Overall, this solution efficiently handles large datasets using SQL window functions and aggregation.

This SQL query provides a clean and efficient way to determine the top two highest-grossing products within each category in Amazon’s dataset. Mastering this type of query is essential for Amazon SQL interviews, as it tests fundamental skills in filtering, aggregation, ranking, and partitioning data.

---

*Originally published on [Medium](https://medium.com/@think-data/amazons-sql-question-1-f673b276f1cd).*

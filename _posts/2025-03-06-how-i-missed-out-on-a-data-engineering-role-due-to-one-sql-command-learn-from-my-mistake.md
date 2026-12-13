---
layout: post
title: "How I Missed Out on a Data Engineering Role Due to One SQL Command — Learn from My Mistake!"
date: 2025-03-06
categories: data-engineering
tags: []
series: \"SQL & Databases"
canonical_url: "https://medium.com/@think-data/how-i-missed-out-on-a-data-engineering-role-due-to-one-sql-command-learn-from-my-mistake-cf79ec828977"
original_url: "https://medium.com/@think-data/how-i-missed-out-on-a-data-engineering-role-due-to-one-sql-command-learn-from-my-mistake-cf79ec828977"
---

## How I Missed Out on a Data Engineering Role Due to One SQL Command — Learn from My Mistake!

If you’re serious about data engineering, there’s one SQL command you must know: **QUALIFY**.

> I didn’t, and it cost me a job.

But don’t worry — you’ll learn everything about QUALIFY in 5 minutes (or less).

**💡 The Problem:** Filtering Based on a Window Function

Let’s say you need to keep only the most recent order for each customer in an orders table.

Without QUALIFY, your SQL might look like this:

```
WITH ranked_orders AS (
  SELECT 
  customer_id, 
  order_id, 
  order_date,
  ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date DESC) AS rn
  FROM orders
)
SELECT *
FROM ranked_orders
WHERE rn = 1;
```
✅ This works, but notice what happens:

1️⃣ You first compute the *ROW\_NUMBER()* in a Common Table Expression (CTE).

2️⃣ Then, in a separate SELECT, you filter on *rn = 1.*

This extra step is unnecessary and makes your SQL harder to read.

**🔥 The Solution: QUALIFY**

The QUALIFY clause allows you to filter the results of a window function in a single step, without needing a CTE or subquery.

✅ How to Use QUALIFY

```
SELECT 
  customer_id, 
  order_id, 
  order_date,
  ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date DESC) AS rn
FROM orders
QUALIFY rn = 1;
-- or
SELECT 
  customer_id, 
  order_id, 
  order_date
FROM orders
QUALIFY ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date DESC) = 1;
```
**💡 Notice the difference?**

- The window function (*ROW\_NUMBER()*) is calculated inside the query.
- Instead of using *WHERE* (which doesn’t work on window functions), we use *QUALIFY* to filter directly.
- This makes the query shorter, cleaner, and easier to read.

#### 🛠 When Should You Use QUALIFY?

*QUALIFY* is incredibly useful when you need to filter based on window functions like:

✔ ROW\_NUMBER() — Keep only the top-ranked record per group

✔ RANK() — Filter to the top N ranked values

✔ DENSE\_RANK() — Similar to RANK(), but without gaps in rankings

✔ SUM() OVER — Filter on cumulative sums

✔ AVG() OVER — Filter on moving averages

*⚠️ But There’s a Catch… QUALIFY Is Not ANSI SQL*

The QUALIFY clause is not supported in standard ANSI SQL.

Currently, it’s only available in a few databases, including:

• ✅ Big Query

• ✅ Snowflake

• ✅ Teradata

*⚠️ If you migrate to a database like PostgreSQL, MySQL, or SQL Server, your queries will break.*

> To make your SQL more portable, stick to using CTEs or subqueries instead of QUALIFY.

#### 🚀 Final Thoughts

I learned QUALIFY the hard way — in an interview rejection email.

Now, you know it before your next interview.

Want to see more real-world SQL tricks? Drop a comment below!

---

*Originally published on [Medium](https://medium.com/@think-data/how-i-missed-out-on-a-data-engineering-role-due-to-one-sql-command-learn-from-my-mistake-cf79ec828977).*

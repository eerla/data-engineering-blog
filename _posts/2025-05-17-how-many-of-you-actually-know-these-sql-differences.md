---
layout: post
title: "How Many of You Actually Know These SQL Differences?"
date: 2025-05-17
categories: data-engineering
tags: []
series: \"SQL & Databases"
canonical_url: "https://medium.com/@think-data/how-many-of-you-actually-know-these-sql-differences-758eb5412110"
original_url: "https://medium.com/@think-data/how-many-of-you-actually-know-these-sql-differences-758eb5412110"
---

### How Many of You Actually Know These SQL Differences?

SQL is packed with nuances that often confuse developers, leading to inefficiencies and unexpected results. Many people use certain SQL functions interchangeably without fully grasping their key distinctions. Today, let’s clear up some of the most commonly misunderstood differences in SQL. How many of these did you already know?

### 1️⃣ RANK vs. DENSE\_RANK

📌 **RANK** assigns a ranking to rows but leaves gaps if there are ties. 📌 **DENSE\_RANK** also assigns rankings, but without gaps — even when ties exist.

🧐 **Example:**

```
SELECT name, score, 
       RANK() OVER (ORDER BY score DESC) AS rank,
       DENSE_RANK() OVER (ORDER BY score DESC) AS dense_rank
FROM students;
```
If two students have the same score, **RANK** might skip a number (e.g., 1, 2, 2, 4), while **DENSE\_RANK** keeps it continuous (e.g., 1, 2, 2, 3).

### 2️⃣ HAVING vs. WHERE Clause

📌 **WHERE** filters rows **before** grouping. 📌 **HAVING** filters groups **after** the `GROUP BY` clause.

🧐 **Example:**

```
SELECT department, COUNT(*) 
FROM employees 
WHERE salary > 5000  -- Filters individual records
GROUP BY department 
HAVING COUNT(*) > 10; -- Filters groups
```
### 3️⃣ UNION vs. UNION ALL

📌 **UNION** removes duplicates before merging datasets. 📌 **UNION ALL** combines datasets without removing duplicates.

🧐 **Example:**

```
SELECT name FROM employees
UNION 
SELECT name FROM customers; -- Removes duplicates
SELECT name FROM employees
UNION ALL
SELECT name FROM customers; -- Keeps duplicates
```
### 4️⃣ JOIN vs. UNION

📌 **JOIN** merges **columns** from multiple tables based on relationships. 📌 **UNION** merges **rows** from tables with similar structures.

🧐 **Example:**

```
SELECT e.name, d.department 
FROM employees e 
JOIN departments d ON e.department_id = d.id; -- Joining columns
SELECT name FROM employees
UNION 
SELECT name FROM customers; -- Merging rows
```
### 5️⃣ DELETE vs. DROP vs. TRUNCATE

📌 **DELETE** removes specific rows and allows filtering with `WHERE`. 📌 **DROP** removes an entire table, database, or schema. 📌 **TRUNCATE** removes all rows but keeps the table structure intact.

🧐 **Example:**

```
DELETE FROM employees WHERE id = 10; -- Removes one record
TRUNCATE TABLE employees; -- Removes all records, faster than DELETE
DROP TABLE employees; -- Deletes table completely
```
### 6️⃣ CTE vs. TEMP TABLE

📌 **CTE (Common Table Expression)** is a temporary result set used only in the query. 📌 **TEMP TABLE** is a physical table that exists for the session.

🧐 **Example:**

```
WITH CTE AS (
    SELECT department, AVG(salary) AS avg_salary 
    FROM employees GROUP BY department
)
SELECT * FROM CTE; -- CTE used within this query only
CREATE TEMP TABLE temp_employees AS 
SELECT * FROM employees WHERE salary > 5000; -- Persists during session
```
### 7️⃣ SUBQUERIES vs. CTE

📌 **SUBQUERIES** are nested inside a main query. 📌 **CTEs** improve readability and can be reused within the same query.

🧐 **Example:**

```
SELECT name FROM employees 
WHERE department_id IN (SELECT id FROM departments WHERE name = 'HR'); -- Subquery
WITH HR_Departments AS (SELECT id FROM departments WHERE name = 'HR')
SELECT name FROM employees WHERE department_id IN (SELECT id FROM HR_Departments); -- CTE
```
### 8️⃣ ISNULL vs. COALESCE

📌 **ISNULL** replaces NULL with a specific value and only accepts two parameters. 📌 **COALESCE** returns the first non-NULL value from multiple inputs.

🧐 **Example:**

```
SELECT ISNULL(NULL, 'Default'); -- Returns 'Default'
SELECT COALESCE(NULL, '', 'Fallback', 'Final'); -- Returns ''
```
### 9️⃣ INTERSECT vs. INNER JOIN

📌 **INTERSECT** returns common rows from two queries. 📌 **INNER JOIN** merges matching rows based on a condition.

🧐 **Example:**

```
SELECT id FROM employees 
INTERSECT 
SELECT id FROM managers; -- Returns common IDs in both sets
SELECT employees.id FROM employees 
INNER JOIN managers ON employees.id = managers.id; -- Joins data from both tables
```
### 🔟 EXCEPT vs. NOT IN

📌 **EXCEPT** returns rows that exist in the first query but not in the second. 📌 **NOT IN** filters rows based on a list of values.

🧐 **Example:**

```
SELECT id FROM employees 
EXCEPT 
SELECT id FROM terminated_employees; -- Returns active employees
SELECT id FROM employees 
WHERE id NOT IN (SELECT id FROM terminated_employees); -- Alternative approach
```
### Final Thoughts

SQL differences like these can make or break performance and accuracy. How many of these were new to you? Let me know which ones you’ve used or struggled with!

***If you are aspiring Data Engineer or a Data Engineer trying to add more weight to your skill bag or even if you are interested in topics like this, please do hit the Follow 👉 and Clap 👏 show your support, it might not be much but definitely boosts my confidence to pump more use case based content on different Data Engineering tools.***

---

*Originally published on [Medium](https://medium.com/@think-data/how-many-of-you-actually-know-these-sql-differences-758eb5412110).*

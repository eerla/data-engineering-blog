---
layout: post
title: "How Bad Data Modeling Quietly Breaks Analytics (And Why Most Data Engineers Don’t Notice)"
date: 2026-02-02
categories: data-engineering
tags: []
series: \"Data Pipelines"
canonical_url: "https://medium.com/@think-data/how-bad-data-modeling-quietly-breaks-analytics-and-why-most-data-engineers-dont-notice-72640d9354f3"
original_url: "https://medium.com/@think-data/how-bad-data-modeling-quietly-breaks-analytics-and-why-most-data-engineers-dont-notice-72640d9354f3"
---

I built rock-solid Spark jobs, partitioned everything perfectly, wrote SQL that made DBAs jealous, and delivered data on time. Everything worked. Jobs ran green. Dashboards loaded.

And yet… the analytics were wrong.

Not *obviously* wrong. Subtly wrong. The most dangerous kind.

It took me time — and pain — to realize this:

> ***Bad data modeling doesn’t usually break pipelines. It breaks trust.***

### The illusion: “If the data is there, analytics will work”

Most data engineers (my past self-included) approach modeling like this:

- Normalize the data
- Avoid duplication
- Preserve source structure
- Keep it “clean”

This mindset works well for:

- OLTP systems
- Application databases
- Raw and staging layers

But analytics has a **different goal**:

> Analytics is not about storing data correctly. It’s about answering questions correctly.

Bad modeling doesn’t throw errors. It produces *believable lies*.

### Failure mode #1: Over-normalized models that kill meaning

One of the most common mistakes is pushing **3NF-style normalization** into analytics.

You end up with models like:

- orders
- order\_items
- products
- product\_categories
- departments
- customers
- customer\_addresses
- cities
- states
- countries

From a database theory perspective — beautiful. Looks perfect on an ER diagram

From an analytics perspective — a disaster. Watch what happens when an analyst wants “revenue by category last month”

```
SELECT 
  c.category_name,
  SUM(ol.quantity * ol.unit_price) AS revenue
FROM orders o
JOIN order_lines ol ON o.order_id = ol.order_id
JOIN products p ON ol.product_id = p.product_id
JOIN categories c ON p.category_id = c.category_id
JOIN subcategories sc ON c.subcategory_id = sc.subcategory_id  -- wait, do we need this?
WHERE o.order_date >= '2025-01-01'
  AND o.order_date < '2026-02-01'
GROUP BY c.category_name;
```
### What breaks?

- Queries require 7–10 joins
- Analysts make mistakes
- BI tools generate inefficient SQL
- Metrics differ depending on join path

Two analysts write two queries. Both are “correct”. Both produce different numbers.

Now no one trusts the dashboard. Fix it by denormalizing for analytics (star schema)

> If your analytics query needs more than 3 joins, your model needs review.

```
-- fact_sales
SELECT 
  dim_category.category_name,
  SUM(revenue) AS revenue
FROM fact_sales f
JOIN dim_category c ON f.category_key = c.category_key
WHERE f.order_date >= '2025-01-01'
  AND f.order_date < '2026-02-01'
GROUP BY dim_category.category_name;
```
### Failure mode #2: No clear grain = silent double counting

This one is subtle and extremely common.

Let’s say you build a “sales” table.

But:

- Sometimes it’s one row per order
- Sometimes one row per order item
- Sometimes one row per payment

Nobody explicitly defined the grain.

Now someone runs:

`SELECT SUM(amount) AS total_revenue FROM sales;`
Is that:

- Revenue per order?
- Revenue per item?
- Revenue per payment?

The query runs fine. You get $1.8M. Looks plausible. Put it in a dashboard. But the table has one row per line item. Real revenue is $1.2M.

No error. No alert. Just a lie.

Fix: Explicit grain in table name and structure

```
-- fact_sales_by_order_line (grain clearly declared)
SELECT SUM(line_revenue) AS total_revenue
FROM fact_sales_by_order_line;
-- or
-- fact_sales_by_order (aggregated at order grain)
SELECT SUM(order_revenue) AS total_revenue
FROM fact_sales_by_order;
```
> ***Undefined grain is the fastest way to corrupt analytics without anyone noticing.***

### Failure mode #3: Dimensions that overwrite history

This is where I personally had my “oh shit” moment. Imagine a customer moves from New York to California. If you overwrite their address in the customer table:

- All historical orders now appear as California revenue

Your “revenue by state last year” report silently changes.

No pipeline failed. No alert fired. No one noticed — until finance asked why numbers shifted.

This is not a data freshness problem. It’s a **modeling problem**.

```
-- dim_customer (Type 1 - overwrites)
UPDATE dim_customer 
SET state = 'New York' 
WHERE customer_id = 12345;
```
Slowly Changing Dimensions exist for a reason:

```
-- Expire old row
UPDATE dim_customer 
SET valid_to = '2026-01-31', is_current = false
WHERE customer_id = 12345 AND is_current = true;
-- Insert new row with validity dates
INSERT INTO dim_customer (
  customer_key, customer_id, name, state, 
  valid_from, valid_to, is_current
)
VALUES (
  next_key(), 12345, 'John Doe', 'New York',
  '2026-02-01', '9999-12-31', true
);
```
> **Facts are immutable. Context is not.**

Ignoring that breaks time-based analytics. If you’re not using Type 2 SCDs for location, status, or category changes, you’re building unreliable analytics. No excuses.

### Failure mode #4: Metrics defined in logic instead of models

Another classic anti-pattern:

- Revenue is calculated differently in 5 dashboards
- Each analyst applies their own filters
- Business logic lives in ad-hoc SQL

> One includes refunds. One doesn’t. One excludes trials. Another forgets. Every team has their own “version of the truth.”

```
-- Dashboard A
SUM(amount) WHERE status = 'paid';
-- Dashboard B
SUM(amount - refund_amount) WHERE status != 'canceled';
```
This happens when:

- Fact tables aren’t clearly defined
- Measures aren’t centralized
- Dimensions don’t encode business meaning

The result:

- “Why does this dashboard say 1.2M and that one says 1.1M?”
- Endless Slack threads
- Loss of credibility

Fix it by using centralized measures in the model. One definition. One truth.

```
-- fact_sales with clean, pre-calculated measures
SELECT SUM(net_revenue) AS total_revenue  -- already accounts for refunds, discounts, etc.
FROM fact_sales
WHERE is_trial = false;
```
The data exists — but the **model doesn’t enforce truth**. If your key metrics aren’t pre-aggregated or clearly defined in the model, you’re not a data engineer — you’re a dashboard plumber.

### Failure mode #5: Modeling for storage instead of consumption

You love small tables. No duplication. Clever reusable dimensions. You save 50 GB of storage.

But every query takes 10 seconds and 8 joins. Analysts spend hours debugging instead of analyzing.

**You optimized the wrong thing.**

The most expensive resource in analytics isn’t storage. It’s **analyst time and trust**.

Data engineers often optimize for:

- Less duplication
- Smaller tables
- Reusability

Analytics teams optimize for:

- Speed of understanding
- Simplicity
- Correctness under pressure

These goals are not the same.

A star schema might look “inefficient” on paper:

- Repeated city names
- Repeated categories
- Wide dimension tables

But it optimizes for the most expensive resource in analytics:

**Human attention**. Storage is cheap. Human attention is priceless. Stop being stingy with denormalization.

### The turning point: Thinking in facts and dimensions

Don’t model data to make databases happy. Model data to make **decisions trustworthy**. Stop asking:

> “How do I store this efficiently?”

And start asking:

> *“What event am I measuring, and* How do I make this question impossible to answer wrong?”

That’s when modeling changes from:

- Tables → Meaning
- Joins → Questions
- Pipelines → Decisions

Facts become:

- Immutable
- Clearly defined
- Aggregation-safe

Dimensions become:

- Descriptive
- Intentionally denormalized
- Historically aware

### Why bad modeling is worse than bad data

Bad data is visible:

- Nulls
- Duplicates
- Missing rows

Bad modeling is invisible:

- Numbers look right
- Dashboards load
- Decisions get made

And those decisions? They’re wrong.

> ***Bad modeling doesn’t crash systems. It quietly erodes trust — and trust is almost impossible to rebuild.***

### What I wish I knew earlier

If I could go back, I’d tell my younger self:

- Define grain before writing code
- Default to star schema for analytics
- Treat dimensions as evolving truth
- Model for queries, not storage
- Optimize for clarity over cleverness

Pipelines move data but real job is to **enable truth. Models create understanding.**

### Final thought

If you’re a data engineer who recently realized:

> *“I thought I knew modeling… but I didn’t”,* That’s not a weakness. That’s the moment you start doing **real analytics engineering**.

- *Ralph Kimball. The Data Warehouse Toolkit, 3rd Edition — classic guide on facts, dimensions, and star schemas.*
- *“Slowly Changing Dimensions” (Kimball Methodology) — how to preserve history in dimension tables.*

***If you’re building, learning, or simply enjoy thinking about systems beyond surface-level tooling, feel free to follow or leave a clap 👏. It’s a small signal, but it helps me continue writing honest, use-case-driven content around data engineering and design. Thank you for reading.*** ❤️

---

*Originally published on [Medium](https://medium.com/@think-data/how-bad-data-modeling-quietly-breaks-analytics-and-why-most-data-engineers-dont-notice-72640d9354f3).*

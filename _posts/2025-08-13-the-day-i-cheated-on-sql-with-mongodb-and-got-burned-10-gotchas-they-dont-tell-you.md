---
layout: post
title: "The Day I Cheated on SQL with MongoDB… and Got Burned (10 Gotchas They Don’t Tell You)"
date: 2025-08-13
categories: data-engineering
tags: []
series: \"SQL & Databases"
canonical_url: "https://medium.com/@think-data/the-day-i-cheated-on-sql-with-mongodb-and-got-burned-10-gotchas-they-dont-tell-you-12330acb1788"
original_url: "https://medium.com/@think-data/the-day-i-cheated-on-sql-with-mongodb-and-got-burned-10-gotchas-they-dont-tell-you-12330acb1788"
---

### The Day I Cheated on SQL with MongoDB… and Got Burned (10 Gotchas They Don’t Tell You)

I’ve been in a committed relationship with SQL for years. We had our ups and downs — deadlocks, indexes that ghosted me — but we understood each other. Then I met MongoDB. Flexible, schema-less, the “cool” database everyone raved about at tech meetups. I thought, *why not try something new?* Boy, did I get schooled. Here’s what I wish someone had told me before I brought my SQL brain into MongoDB’s free-spirited NoSQL world.

In SQL, I could normalize data like a pro: a `customers` table here, an `orders` table there, a `JOIN`, and everything came together. MongoDB? No joins. You either:

1. Embed customer data in every order document.
2. Run multiple queries and stitch it together in your app.

```
# Embedding customer data in an order
order = {
    "order_id": 1,
    "customer": {
        "id": 123,
        "name": "Ben",
        "email": "ben@example.com"
    }
}
db.orders.insert_one(order)
```
If Ben changes his email, you must update *every* order document. In SQL, a single `UPDATE` would suffice. In MongoDB? Good luck.

### 2. Schema-less? More Like Schema-on-the-Honor-System

MongoDB lets you write inconsistent data without complaint:

```
# Inconsistent documents
db.customers.insert_one({"name": "Ben", "age": 33})
db.customers.insert_one({"fullName": "Ben Tyler", "age": "thirty-three"})
```
SQL would enforce consistency. MongoDB just says, “Sure, whatever.” This flexibility is great — until your analytics pipeline crashes because `age` is a string in half your documents. **Lesson**: Enforce schemas at the application level or use MongoDB's Schema Validation.

SQL often figures out query plans for you. MongoDB? Without an explicit index, you’re scanning millions of documents. MongoDB doesn’t auto-index every field.

**Python Example:**

```
# Without an index on 'email', this is a full collection scan
result = db.customers.find_one({"email": "ben@example.com"})
# Create an index to avoid scans
db.customers.create_index("email")
```
I learned this when a “simple” query took *minutes*.

In SQL, an `INSERT` followed by a `SELECT` shows the new data. MongoDB, especially in sharded or replica set setups, might return old data briefly due to *eventual consistency*. This can break app assumptions if you’re not careful.

Multi-document transactions exist in newer MongoDB versions but come with a performance cost. Coming from SQL’s ACID guarantees, you’ll need to rethink data modeling and updates.

**Python Example:**

```
from pymongo import MongoClient
client = MongoClient()
with client.start_session() as session:
    with session.start_transaction():
        db.orders.insert_one({"order_id": 2, "amount": 100}, session=session)
        db.inventory.update_one({"item": "book"}, {"$inc": {"stock": -1}}, session=session)
```
`SELECT status, COUNT(*) FROM orders GROUP BY status;`
MongoDB’s equivalent requires an aggregation pipeline:

**Python Example:**

```
pipeline = [
    {"$group": {"_id": "$status", "count": {"$sum": 1}}}
]
result = db.orders.aggregate(pipeline)
```
Chaining `$match`, `$project`, `$unwind`, or `$lookup` (MongoDB’s pseudo-join) gets complex fast.

### 7. Model from Queries, Not from Data

SQL taught me to model for data integrity. MongoDB teaches modeling for query patterns. Without knowing your access patterns, you’ll create performance bottlenecks.

### 8. Document Size and Partition Keys Can Ruin Your Day

MongoDB has a 16MB document size limit. Overstuff a document, and writes fail. Poor shard key choices in sharded setups also cause massive slowdowns.

### 9. Backups and Migrations Are… Not Fun

SQL: `pg_dump` and a coffee. MongoDB: Depending on cluster size, replication, and sharding, backups and migrations can become a weekend project.

### 10. Vendor Lock-in Is Real

SQL is mostly portable. MongoDB’s query language, BSON quirks, and aggregation syntax are unique. You’re learning a database-specific language.

### Final Thought

Switching from SQL to MongoDB is like moving from a structured corporate office to a startup in a garage:

- More freedom.
- Fewer rules.
- Way more chaos if you’re not disciplined.

I’m not saying avoid MongoDB. I’m saying: if you’re from SQL, unlearn before you learn. Next time, I’m reading the fine print before swiping right on a database.

***If you are aspiring Data Engineer or a Data Engineer trying to add more weight to your skill bag or even if you are interested in topics like this, please do hit the Follow 👉 and Clap 👏 show your support, it might not be much but definitely boosts my confidence to pump more use case based content on different Data Engineering tools.***

---

*Originally published on [Medium](https://medium.com/@think-data/the-day-i-cheated-on-sql-with-mongodb-and-got-burned-10-gotchas-they-dont-tell-you-12330acb1788).*

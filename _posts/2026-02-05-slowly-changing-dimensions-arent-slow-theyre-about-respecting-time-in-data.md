---
layout: post
title: "Slowly Changing Dimensions Aren’t Slow — They’re About Respecting Time in Data"
date: 2026-02-05
categories: data-engineering
tags: []
canonical_url: "https://medium.com/@think-data/slowly-changing-dimensions-arent-slow-they-re-about-respecting-time-in-data-e3c64d088fd5"
original_url: "https://medium.com/@think-data/slowly-changing-dimensions-arent-slow-they-re-about-respecting-time-in-data-e3c64d088fd5"
---

### Slowly Changing Dimensions Aren’t Slow — They’re About Respecting Time in Data

#### **We treat data like it exists in a single moment. But reality? Reality has a timeline.**

When a customer moves from New York to Boston, what happens to their old address? When an employee switches departments, do we erase where they came from? When a product price changes, do we pretend it was always that way?

Most databases answer these questions wrong. They overwrite. They forget. They lie about the past.

**Slowly Changing Dimensions aren’t about being slow — they’re about respecting that data has a history.** And how you handle that history determines whether your analytics tell the truth or just the most recent version of it.

There are 7 types of SCD. Each one makes a different trade-off between performance, simplicity, and historical accuracy. Let’s break them down — not as academic theory, but as real choices you’ll face every time you design a table.

### Type 0: Retain the Original

- History is irrelevant because change is impossible
- The value is treated as **timeless truth**
- No updates, no versions, no debate

> *“This attribute is outside time.”*

🧠 **Mental model for readers:** Type 0 is when the business says, *“If this changes, something is wrong.”*

**Example:**

```
CREATE TABLE Customer_Type0 (
    CustomerID INT PRIMARY KEY,
    Name VARCHAR(100),
    DateOfBirth DATE
);
INSERT INTO Customer_Type0 VALUES
(1, 'John Doe', '1980-05-15'),
(2, 'Jane Smith', '1992-10-20');
+------------+-------------+--------------+
| CustomerID | Name        | DateOfBirth  |
+------------+-------------+--------------+
| 1          | John Doe    | 1980-05-15   |
+------------+-------------+--------------+
-- Attempting to update DOB is NOT done
-- UPDATE Customer_Type0 SET DateOfBirth = '1981-01-01' WHERE CustomerID = 1;
```
No matter what happens elsewhere, the DOB stays the same.

- **Why it matters:** Ensures historical accuracy for audits, compliance, or reporting.

### Type 1: Overwrite

- Old values are overwritten
- History is intentionally erased
- Only the latest value matters

> “What’s true now is all that counts.”

🧠 **Mental model for readers:** Type 1 is when correctness beats history.

- **When to use it:** When only the current state matters — for example, live stock levels or real-time statuses.

**Example:**

```
CREATE TABLE Supplier_Type1 (
    SupplierID INT PRIMARY KEY,
    SupplierName VARCHAR(100),
    SupplierState CHAR(2)
);
INSERT INTO Supplier_Type1 VALUES
(101, 'XYZ Corp', 'CA');
-- If the state changes, we overwrite
UPDATE Supplier_Type1
SET SupplierState = 'IL'
WHERE SupplierID = 101;
Before:
+------------|-------+
| SupplierID | State |
|------------|-------|
| 101        | CA    |
+------------|-------+
After:
+------------|-------+
| SupplierID | State |
|------------|-------|
| 101        | IL    |
+------------|-------+
-- Result:
-- SupplierID | SupplierName | SupplierState
-- 101        | XYZ Corp     | IL
```
- **Why it matters:** Simple and fast. But once changed, the previous value is gone.

### Type 2: Add New Row

- Every change creates a new row
- Old records are preserved, not mutated
- Time becomes a **first-class column**

> “This was true… until it wasn’t.”

🧠 **Mental model for readers:** Type 2 is a timeline disguised as a table.

- **When to use it:** When historical analysis matters, like tracking employee department changes.

**Example 1:**

```
CREATE TABLE Employee_Type2 (
    EmployeeID INT,
    EmployeeName VARCHAR(100),
    Department VARCHAR(50),
    VersionNumber INT,
    PRIMARY KEY(EmployeeID, VersionNumber)
);
-- Original record
INSERT INTO Employee_Type2 VALUES
(201, 'Alice Johnson', 'Sales', 1);
-- Department change → add new row
INSERT INTO Employee_Type2 VALUES
(201, 'Alice Johnson', 'Marketing', 2);
+-----------+----------+------------+------------+------------+
| EmpID     | Dept     | StartDate  | EndDate    | IsActive   |
+-----------+----------+------------+------------+------------+
| 201       | Sales    | 2020-01-01 | 2022-06-30 | false      |
| 201       | Marketing| 2022-07-01 | NULL       | true       |
+-----------+----------+------------+------------+------------+
-- Query to see history:
-- SELECT * FROM Employee_Type2 WHERE EmployeeID = 201 ORDER BY VersionNumber;
```
**Example 2:**

```
CREATE TABLE Employee_Type2_Enhanced (
    EmployeeID INT,
    EmployeeName VARCHAR(100),
    Department VARCHAR(50),
    EffectiveFrom DATE,
    EffectiveTo DATE,
    IsActive CHAR(1) DEFAULT 'Y',
    PRIMARY KEY(EmployeeID, EffectiveFrom)
);
-- Original record: Employee in Sales
INSERT INTO Employee_Type2_Enhanced VALUES
(201, 'Alice Johnson', 'Sales', '2023-01-01', '9999-12-31', 'Y');
-- Department change: move to Marketing
-- Step 1: Mark old record inactive
UPDATE Employee_Type2_Enhanced
SET EffectiveTo = '2023-06-30', IsActive = 'N'
WHERE EmployeeID = 201 AND IsActive = 'Y';
-- Step 2: Insert new active record
INSERT INTO Employee_Type2_Enhanced VALUES
(201, 'Alice Johnson', 'Marketing', '2023-07-01', '9999-12-31', 'Y');
-- Query to see history:
SELECT *
FROM Employee_Type2_Enhanced
WHERE EmployeeID = 201
ORDER BY EffectiveFrom;
-- Resulting table:
-- EmployeeID | EmployeeName   | Department | EffectiveFrom | EffectiveTo  | IsActive
-- 201        | Alice Johnson  | Sales      | 2023-01-01    | 2023-06-30   | N
-- 201        | Alice Johnson  | Marketing  | 2023-07-01    | 9999-12-31   | Y
```
- `EffectiveFrom` / `EffectiveTo` define the **time window when the row was valid**.
- `IsActive` is a convenience column to quickly filter the current row (`WHERE IsActive='Y'`).
- `9999-12-31` is commonly used as a “high date” to indicate “still active/current.”
- This approach lets you query **both historical states** and **current state** efficiently.
- **Why it matters:** You can query history, see trends, and know what was true *at any point in time*.

### Type 3: Add New Attribute

- Only one previous value is remembered
- History is shallow, but intentional
- The table answers *recent change* questions

> “Tell me where you are now — and where you were just before.”

🧠 **Mental model for readers:** Type 3 remembers *regret*, not history.

- **When to use it:** When only the last known value matters, like tracking previous addresses.

**Example:**

```
CREATE TABLE Customer_Type3 (
    CustomerID INT PRIMARY KEY,
    CustomerName VARCHAR(100),
    CurrentAddress VARCHAR(100),
    PreviousAddress VARCHAR(100)
);
-- Original record
INSERT INTO Customer_Type3 VALUES
(301, 'Mark Thompson', 'New York', NULL);
-- Address change → update previous column
UPDATE Customer_Type3
SET PreviousAddress = CurrentAddress,
    CurrentAddress = 'Boston'
WHERE CustomerID = 301;
+------------+---------------+----------------+
| CustomerID | CurrentAddr   | PreviousAddr  |
+------------+---------------+----------------+
| 301        | Boston        | New York      |
+------------+---------------+----------------+
-- Result:
-- CustomerID | CustomerName | CurrentAddress | PreviousAddress
-- 301        | Mark Thompson| Boston         | New York
```
- **Why it matters:** Simple, avoids row explosion, but history is limited to one previous state.

### Type 4: Separate History Table

- Current data stays clean and fast
- History is pushed into a separate table
- Queries choose between **now** and **then**

> “Operational clarity over analytical convenience.”

🧠 **Mental model for readers:** Type 4 separates *performance* from *auditability*.

- **When to use it:** Useful for performance, auditing, and clear separation of current vs. historical data.
- **Example:**

```
CREATE TABLE Supplier_Type4_Current (
    SupplierID INT PRIMARY KEY,
    SupplierName VARCHAR(100),
    SupplierState CHAR(2)
);
CREATE TABLE Supplier_Type4_History (
    HistoryID INT PRIMARY KEY,
    SupplierID INT,
    PreviousState CHAR(2),
    UpdatedState CHAR(2),
    UpdateDate DATE
);
-- Insert current state
INSERT INTO Supplier_Type4_Current VALUES
(401, 'ABC Suppliers', 'CA');
+-------------------------------------+
| SupplierID | SupplierName    |State |
|------------|-----------------|------|
| 401        | 'ABC Suppliers' | IL   |
+-------------------------------------+
-- Update state → move old value to history
INSERT INTO Supplier_Type4_History (HistoryID, SupplierID, PreviousState, UpdatedState, UpdateDate)
VALUES (1, 401, 'CA', 'IL', '2023-11-01');
UPDATE Supplier_Type4_Current
SET SupplierState = 'IL'
WHERE SupplierID = 401;
+------------------------------------------------------------------+
| HistoryID | SupplierID | PreviousState| UpdatedState| UpdateDate |
|-----------|------------|--------------|-------------|------------|
|     1     |    401     | CA           | IL          | 2023-11-01 |
+------------------------------------------------------------------+
```
- **Why it matters:** Great for heavy auditing or when you want to query only current data efficiently.

### Type 5: Current Value Shortcut

- History exists elsewhere (usually Type 2)
- This table is a shortcut for “current state”
- Dashboards stay fast, analytics stays correct

> “What’s the price right now?”

🧠 **Mental model for readers:** Type 5 is when analytics wants history, but dashboards demand speed.

- **When to use it:** When you need both historical tracking and fast access to the latest value.

**Example:**

```
CREATE TABLE Product_Type5 (
    ProductID INT PRIMARY KEY,
    ProductName VARCHAR(100),
    StandardPrice DECIMAL(10,2),
    CurrentPrice DECIMAL(10,2)
);
-- Original record
INSERT INTO Product_Type5 VALUES
(501, 'Widget A', 10.00, 10.00);
+-----------+-------------+---------------+--------------+
| ProductID | ProductName | StandardPrice | CurrentPrice |
+-----------+-------------+---------------+--------------+
| 501       | Widget A    | 10.00         | 10.00        |
+-----------+-------------+---------------+--------------+
-- Price change → update only current price
UPDATE Product_Type5
SET CurrentPrice = 12.00
WHERE ProductID = 501;
+-----------+-------------+---------------+--------------+
| ProductID | ProductName | StandardPrice | CurrentPrice |
+-----------+-------------+---------------+--------------+
| 501       | Widget A    | 10.00         | 12.00        |
+-----------+-------------+---------------+--------------+
```
- **Why it matters:** Reduces join complexity in reports that mostly need the current state.

### Type 6: Hybrid Approach

- A new row preserves history (Type 2)
- Current values are overwritten (Type 1)
- Previous values are stored explicitly (Type 3)

> “We want everything — and we want it now.”

🧠 **Mental model for readers:** Type 6 accepts that real data models are compromises.

- **When to use it:** For scenarios that require comprehensive history *and* fast access to the current value, like subscription plans or loyalty tiers.

**Example:**

```
CREATE TABLE Customer_Type6 (
    CustomerID INT,
    CustomerName VARCHAR(100),
    SubscriptionPlan VARCHAR(50),
    CurrentPlan VARCHAR(50),
    PreviousPlan VARCHAR(50),
    VersionNumber INT,
    PRIMARY KEY(CustomerID, VersionNumber)
);
-- Original record
INSERT INTO Customer_Type6 VALUES
(601, 'Lucy Parker', 'Basic', 'Basic', NULL, 1);
-- Customer upgrades → new row + previous/current columns updated
INSERT INTO Customer_Type6 VALUES
(601, 'Lucy Parker', 'Premium', 'Premium', 'Basic', 2);
-- Resulting table:
+------------------------------------------------------------------------------------------+
|CustomerID | CustomerName | SubscriptionPlan | CurrentPlan | PreviousPlan | VersionNumber |
+------------------------------------------------------------------------------------------+
| 601        | Lucy Parker  | Basic            | Basic       | NULL         | 1            |
| 601        | Lucy Parker  | Premium          | Premium     | Basic        | 2            |
+------------------------------------------------------------------------------------------+
```
- **Why it matters:** It’s powerful but complex — use it when historical accuracy and query performance are equally important.

### Quick Takeaway

Each SCD type balances **history vs simplicity vs performance**.

- Type 0 → immutable, simple
- Type 1 → overwrite, fastest
- Type 2 → full history, heavier
- Type 3 → limited history, minimal
- Type 4 → history table, audit-friendly
- Type 5 → history + current shortcut
- Type 6 → hybrid, full flexibility

The trick isn’t memorizing types. It’s **choosing the right approach for each attribute**, based on how much history matters and how you want your analytics to behave over time.

***curiosity still on? then you might like reading this:***

***If you’re building data platforms, exploring analytics, or just love thinking about how data actually tells a story, feel free to follow or leave a clap 👏. It’s a small signal, but it helps me keep writing honest, example-driven content about data modeling, fact tables, dimensions, and the patterns that make analytics work.***

***Thanks for reading and for keeping curiosity alive ❤️.***

---

*Originally published on [Medium](https://medium.com/@think-data/slowly-changing-dimensions-arent-slow-they-re-about-respecting-time-in-data-e3c64d088fd5).*

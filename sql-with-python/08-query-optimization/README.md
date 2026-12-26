# Assessment 8 — Query Optimization

Compare `EXPLAIN QUERY PLAN` before and after adding an index on `orders(customer_id)`.

## What the script shows

1. A filter on `customer_id` before the index (table scan)
2. The same filter after the index (index lookup)
3. A join between `customers` and `orders` before and after the index

## When an index should NOT be used

- The table is tiny, so scanning it is already fast
- The query returns most rows, so the index does not reduce work
- The column is updated often, and each write also updates the index
- The filter wraps the column in a function, such as `LOWER(city)`
- The column has poor selectivity, for example a flag that is true for most rows

## Run

```bash
python3 sql-with-python/08-query-optimization/run.py
```

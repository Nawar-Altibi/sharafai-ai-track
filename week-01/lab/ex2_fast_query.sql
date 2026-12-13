-- Exercise 2 - Optimised query (MySQL 8, orders ~5M rows)

-- Indexes
CREATE INDEX idx_customers_city ON customers (city, id);
CREATE INDEX idx_orders_customer_created ON orders (customer_id, created_at, total);

-- Query
SELECT o.id, o.customer_id, c.name, o.total, o.created_at
FROM orders AS o
JOIN customers AS c ON c.id = o.customer_id
WHERE c.city = 'Damascus'
  AND o.created_at >= '2025-01-01'
  AND o.created_at <  '2026-01-01'
ORDER BY o.total DESC;

-- Why it is faster
-- 1. YEAR(created_at) wraps the column in a function, so MySQL cannot use an index on it.
--    A half-open date range (>= 2025-01-01 AND < 2026-01-01) is sargable and covers the whole year.
-- 2. The IN (subquery) becomes a JOIN: MySQL finds the few Damascus customers through
--    idx_customers_city, then looks up only their orders through idx_orders_customer_created
--    (customer_id first, then the created_at range), instead of scanning 5M rows.
-- 3. Selecting only the needed columns (no SELECT *) lets the composite index cover the
--    query (customer_id, created_at, total + the PK id), so fewer table reads and less data sent.
-- Check with: EXPLAIN ANALYZE <query>;  -- expect type=ref/range, no full scan on orders.

-- Example SQL checks for a loaded orders table

-- 1. Total records
SELECT COUNT(*) AS total_records
FROM orders;

-- 2. Duplicate record IDs
SELECT record_id, COUNT(*) AS duplicate_count
FROM orders
GROUP BY record_id
HAVING COUNT(*) > 1;

-- 3. Missing critical fields
SELECT *
FROM orders
WHERE record_id IS NULL
   OR customer_email IS NULL
   OR order_date IS NULL;

-- 4. Invalid quantity or price
SELECT *
FROM orders
WHERE quantity <= 0
   OR unit_price <= 0;

-- 5. Invalid status values
SELECT *
FROM orders
WHERE LOWER(status) NOT IN ('pending', 'processed', 'shipped', 'cancelled');

-- 6. Daily data quality summary
SELECT
    CAST(order_date AS DATE) AS load_date,
    COUNT(*) AS total_records,
    SUM(CASE WHEN customer_email IS NULL THEN 1 ELSE 0 END) AS missing_email_count,
    SUM(CASE WHEN quantity <= 0 THEN 1 ELSE 0 END) AS invalid_quantity_count
FROM orders
GROUP BY CAST(order_date AS DATE)
ORDER BY load_date;

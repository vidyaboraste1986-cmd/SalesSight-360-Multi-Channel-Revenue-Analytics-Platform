
-- ============================================
-- SalesSight 360
-- Multi-Channel Revenue Analytics Platform
-- SQL Business Analysis
-- Database: SQLite
-- ============================================


-- 1. TOTAL REVENUE
SELECT
    ROUND(SUM(order_amount), 2) AS total_revenue
FROM orders;


-- 2. TOTAL NUMBER OF ORDERS
SELECT
    COUNT(*) AS total_orders
FROM orders;


-- 3. TOTAL PAYMENT COLLECTION
SELECT
    ROUND(SUM(payment_amount), 2) AS total_payment_collection
FROM payments;


-- 4. OUTSTANDING PAYMENT BALANCE
SELECT
    ROUND(
        (SELECT SUM(order_amount) FROM orders)
        -
        (SELECT SUM(payment_amount) FROM payments),
        2
    ) AS outstanding_balance;


-- 5. REVENUE BY REGION
SELECT
    region,
    COUNT(*) AS total_orders,
    ROUND(SUM(order_amount), 2) AS total_revenue
FROM orders
GROUP BY region
ORDER BY total_revenue DESC;


-- 6. REVENUE BY PRODUCT
SELECT
    product,
    COUNT(*) AS total_orders,
    ROUND(SUM(order_amount), 2) AS total_revenue
FROM orders
GROUP BY product
ORDER BY total_revenue DESC;


-- 7. PAYMENT STATUS SUMMARY
SELECT
    payment_status,
    COUNT(*) AS payment_records,
    ROUND(SUM(payment_amount), 2) AS amount_collected
FROM payments
GROUP BY payment_status
ORDER BY amount_collected DESC;


-- 8. LEAD CONVERSION RATE
SELECT
    COUNT(*) AS total_leads,
    SUM(
        CASE WHEN deal_status = 'Won'
             THEN 1 ELSE 0 END
    ) AS won_leads,
    ROUND(
        100.0 * SUM(
            CASE WHEN deal_status = 'Won'
                 THEN 1 ELSE 0 END
        ) / COUNT(*),
        2
    ) AS conversion_rate_percent
FROM crm;


-- 9. LEADS BY SALES STAGE
SELECT
    stage,
    COUNT(*) AS total_leads
FROM crm
GROUP BY stage
ORDER BY total_leads DESC;


-- 10. REVENUE BY SALES REPRESENTATIVE
SELECT
    sales_rep,
    COUNT(*) AS total_orders,
    ROUND(SUM(order_amount), 2) AS total_revenue
FROM orders
GROUP BY sales_rep
ORDER BY total_revenue DESC;


-- 11. REVENUE BY SALES CHANNEL
SELECT
    channel,
    COUNT(*) AS total_orders,
    ROUND(SUM(order_amount), 2) AS total_revenue
FROM orders
GROUP BY channel
ORDER BY total_revenue DESC;


-- 12. MONTHLY REVENUE TREND
SELECT
    strftime('%Y-%m', order_date) AS sales_month,
    COUNT(*) AS total_orders,
    ROUND(SUM(order_amount), 2) AS monthly_revenue
FROM orders
GROUP BY strftime('%Y-%m', order_date)
ORDER BY sales_month;


-- 13. TOP 10 CUSTOMERS BY REVENUE
SELECT
    customer_id,
    COUNT(*) AS total_orders,
    ROUND(SUM(order_amount), 2) AS total_revenue
FROM orders
GROUP BY customer_id
ORDER BY total_revenue DESC
LIMIT 10;


-- 14. AVERAGE ORDER VALUE
SELECT
    ROUND(AVG(order_amount), 2) AS average_order_value
FROM orders;


-- 15. REVENUE BY REGION AND PRODUCT
SELECT
    region,
    product,
    COUNT(*) AS total_orders,
    ROUND(SUM(order_amount), 2) AS total_revenue
FROM orders
GROUP BY region, product
ORDER BY region, total_revenue DESC;

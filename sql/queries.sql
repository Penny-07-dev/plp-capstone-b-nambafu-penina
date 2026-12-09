
-- PesaPap Customer Activity and Retention Analytics
-- SQL queries will be added after the datasets are created.

-- Query 1: Total number of registered users
SELECT COUNT(*) AS total_users
FROM users;

-- Query 2: Total transactions and transaction value by product
SELECT
    product,
    COUNT(*) AS transaction_count,
    SUM(amount) AS total_transaction_value
FROM transactions
GROUP BY product;

-- Query 3: Acquisition channels with at least 100 users
SELECT
    acquisition_channel,
    COUNT(*) AS total_users
FROM users
GROUP BY acquisition_channel
HAVING COUNT(*) >= 100;

-- Query 4: Join users and transactions to analyse user activity
SELECT
    u.acquisition_channel,
    COUNT(t.txn_id) AS total_transactions,
    SUM(t.amount) AS total_value
FROM users AS u
JOIN transactions AS t
    ON u.user_id = t.user_id
GROUP BY u.acquisition_channel;

-- Query 5: Monthly transaction value and previous month comparison
WITH monthly_revenue AS (
    SELECT
        strftime('%Y-%m', txn_date) AS month,
        SUM(amount) AS revenue
    FROM transactions
    GROUP BY strftime('%Y-%m', txn_date)
)
SELECT
    month,
    revenue,
    LAG(revenue) OVER (ORDER BY month) AS previous_month_revenue
FROM monthly_revenue
ORDER BY month;

-- 1. Total GMV (Captured işlemler)
SELECT
    SUM(amount) AS total_gmv
FROM fct_payments
WHERE status = 'captured';


-- 2. Capture Rate (authorized -> captured oranı)
SELECT
    COUNT(CASE WHEN status = 'captured' THEN 1 END) * 1.0
    / COUNT(*) AS capture_rate
FROM fct_payments;


-- 3. Payment Method bazlı işlem sayısı ve GMV
SELECT
    d.payment_method,
    COUNT(*) AS transaction_count,
    SUM(f.amount) AS total_amount
FROM fct_payments f
JOIN dim_payment_method d
    ON f.payment_method_id = d.payment_method_id
GROUP BY d.payment_method
ORDER BY total_amount DESC;

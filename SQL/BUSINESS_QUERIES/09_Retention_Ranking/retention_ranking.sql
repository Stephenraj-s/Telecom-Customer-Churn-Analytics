--PROBLEM 19--
WITH segment_churn AS (
    SELECT
        contract,
        tenuregroup,
        COUNT(*) AS total_customers,
        COUNT(
            CASE
                WHEN churn = 'Yes' THEN 1
            END
        ) AS churn_customers,
        ROUND(
            COUNT(CASE WHEN churn = 'Yes' THEN 1 END)
            * 100.0 / COUNT(*),
            2
        ) AS churn_percentage
    FROM customers
    GROUP BY contract, tenuregroup
)
SELECT
    contract,
    tenuregroup,
    total_customers,
    churn_customers,
    churn_percentage,
    RANK() OVER (
        ORDER BY churn_percentage DESC
    ) AS retention_priority_rank
FROM segment_churn
ORDER BY retention_priority_rank;

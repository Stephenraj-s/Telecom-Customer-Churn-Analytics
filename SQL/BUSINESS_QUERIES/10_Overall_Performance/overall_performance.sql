---PROBLEM 20---
SELECT
    contract,
    COUNT(*) AS total_customers,
    COUNT(
        CASE
            WHEN churn = 'Yes' THEN 1
        END
    ) AS churn_customers,
    COUNT(
        CASE
            WHEN churn = 'No' THEN 1
        END
    ) AS retained_customers,
    ROUND(
        COUNT(CASE WHEN churn = 'Yes' THEN 1 END)
        * 100.0 / COUNT(*),
        2
    ) AS churn_percentage,
    ROUND(
        SUM(monthlycharges),
        2
    ) AS total_monthly_revenue,
    ROUND(
        SUM(
            CASE
                WHEN churn = 'Yes' THEN monthlycharges
                ELSE 0
            END
        ),
        2
    ) AS monthly_revenue_at_risk
FROM customers
GROUP BY contract
ORDER BY monthly_revenue_at_risk DESC;





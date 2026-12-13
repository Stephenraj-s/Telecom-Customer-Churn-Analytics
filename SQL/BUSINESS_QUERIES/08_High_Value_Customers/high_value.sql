---PROBLEM 17--
select
    Contract,
    count(*) as total_high_value_churned_customers,
    sum(MonthlyCharges) as total_monthly_revenue_at_risk,
    ROUND(
        avg(MonthlyCharges),
        2
    ) as avg_monthly_charges
from customers
where Churn = 'Yes'
and MonthlyCharges > (
    select avg(MonthlyCharges)
    from customers
)
group by Contract
order by total_monthly_revenue_at_risk desc;

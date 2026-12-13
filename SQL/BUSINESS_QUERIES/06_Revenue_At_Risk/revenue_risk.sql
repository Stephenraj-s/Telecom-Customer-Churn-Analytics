---PROBLEM 13---
select
   contract,
   count(*) as total_churn_customers,
   sum(monthlycharges) as total_monthly_revenue_risk,
   round(
      avg(monthlycharges),
	  2
   ) as avg_monthly_charges_churn_customers
from customers
where churn = 'Yes'
group by contract
order by total_monthly_revenue_risk desc;

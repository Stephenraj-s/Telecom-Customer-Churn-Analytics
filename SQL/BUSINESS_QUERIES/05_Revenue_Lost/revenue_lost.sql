
---PROBLEM 12---
select
   count(*) as total_churn_customers,
   sum(monthlycharges) as total_monthly_revenue_lost,
   round(
      avg(monthlycharges),
	  2
   ) as avg_monthly_charges_churn_cus
from customers
where churn = 'Yes'
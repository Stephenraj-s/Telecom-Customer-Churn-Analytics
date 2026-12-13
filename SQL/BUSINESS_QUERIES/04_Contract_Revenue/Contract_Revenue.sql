
----PROBLEM 11--
select
    contract,
	count(*) as total_customers,
	sum(monthlycharges) as total_monthly_revenue,
	avg(monthlycharges) as avg_monthly_charges
from customers
group by contract;
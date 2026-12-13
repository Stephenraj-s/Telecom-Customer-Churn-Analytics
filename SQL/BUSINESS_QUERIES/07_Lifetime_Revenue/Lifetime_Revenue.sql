--PROBLEM 7--
select
   contract,
   count(*) as total_customers,
   sum(totalcharges) as total_lifetime_revenue,
   round(
      avg(totalcharges),
	  2
   )as avg_lifetime_revenue
from customers
group by contract;
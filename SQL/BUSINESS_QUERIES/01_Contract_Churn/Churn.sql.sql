---problem 1--

select
    contract,
	count(*) as total_customers,
    count (
	case 
	   when churn = 'Yes' then 1
    end
) as churn_customers,
    round(
    count(case when churn = 'Yes' then 1 end)
	* 100.0 / count(*),
	2
) as churn_percentage	
from customers
group by contract;


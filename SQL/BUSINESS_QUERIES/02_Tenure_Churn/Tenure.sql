--- PROBLEM 2 ---

select
    tenuregroup,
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
group by tenuregroup;


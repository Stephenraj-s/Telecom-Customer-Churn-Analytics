--- PROBLEM 6---
select 
   count(*) as total_customers,
   count(
   case 
      when churn = 'Yes' then 1
   end
)as churn_customers,
   round(
   count(case when churn = 'Yes' then 1 end)
   * 100.0 / count(*),
   2
) as churn_percentage,
   case
   when monthlycharges <=35 then 'Low'
   when monthlycharges >35 and monthlycharges <=70 then 'Medium'
   else 'High'
end as charge_segment
from customers
group by charge_segment;
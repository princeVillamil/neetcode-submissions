-- Write your query below
SELECT name FROM sales_person
WHERE sales_id not in (
    SELECT sales_id FROM orders 
    WHERE (SELECT name from company WHERE orders.com_id = com_id) = 'CRIMSON'
) 


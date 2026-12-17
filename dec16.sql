'''Rank customers based on total spending.'''
WITH customer_totals AS (SELECT customers.customer_id, customers.customer_name,
SUM(orders.quantity * products.price) AS total_spending
FROM customers
INNER JOIN orders ON customers.customer_id = orders.customer_id
INNER JOIN products ON orders.product_id = products.product_id
Group BY customers.customer_id, customers.customer_name
)
SELECT customer_name, total_spending, RANK() OVER (ORDER BY total_spending
DESC) AS spending_rank
FROM customer_totals;

'''Show categories where total sales amount is greater than 50000.'''
SELECT products.category, SUM(orders.quantity * products.price) AS total_sales
FROM orders
INNER JOIN products ON orders.product_id = products.product_id
GROUP BY products.category
HAVING SUM(orders.quantity * products.price)> 50000;

SELECT customers.customer_name, orders.order_date
FROM customers
INNER JOIN orders
ON orders.customer_id = customers.customer_id;

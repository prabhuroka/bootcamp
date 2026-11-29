SQL Practice Assessment
Scenario
You are working for an e-commerce company.
You have 3 tables:
● Customers
● Orders
● Products
Students need to solve queries using:
● WHERE
● JOIN
● GROUP BY
● HAVING
● RANK / DENSE_RANK
1. Create Tables
CREATE TABLE customers (
customer_id INT,
customer_name VARCHAR(50),
city VARCHAR(50)
);
CREATE TABLE products (
product_id INT,
product_name VARCHAR(50),
category VARCHAR(50),
price DECIMAL(10,2)
);
CREATE TABLE orders (
order_id INT,
customer_id INT,
product_id INT,
quantity INT,
order_date DATE
);
2. Insert Sample Data
Customers
INSERT INTO customers VALUES
(1, 'Rahul', 'Mumbai'),
(2, 'Anjali', 'Delhi'),
(3, 'Aman', 'Pune'),
(4, 'Sneha', 'Bangalore'),
(5, 'Karan', 'Mumbai');
Products
INSERT INTO products VALUES
(101, 'Laptop', 'Electronics', 70000),
(102, 'Phone', 'Electronics', 40000),
(103, 'Chair', 'Furniture', 5000),
(104, 'Desk', 'Furniture', 12000),
(105, 'Headphones', 'Electronics', 3000);
Orders
INSERT INTO orders VALUES
(1001, 1, 101, 1, '2026-01-10'),
(1002, 1, 105, 2, '2026-01-11'),
(1003, 2, 102, 1, '2026-01-12'),
(1004, 3, 103, 4, '2026-01-13'),
(1005, 4, 104, 1, '2026-01-14'),
(1006, 5, 101, 1, '2026-01-15'),
(1007, 2, 105, 3, '2026-01-16'),
(1008, 3, 102, 1, '2026-01-17'),
(1009, 1, 103, 2, '2026-01-18'),
(1010, 4, 105, 5, '2026-01-19');
SQL Questions
Beginner Level
Q1.
Show all customers from Mumbai.
SELECT * FROM customers Where city = ‘Mumbai’;
Q2.
Show all products with price greater than 10000.
SELECT * FROM products WHERE price > 10000;
Q3.
Show all Electronics products.
SELECT * FROM products WHERE category = ‘Electronics’;
Q4.
Show orders placed after 2026-01-14.
SELECT * FROM orders WHERE order_date > ‘2026-01-14’;
JOIN Questions
Q5.
Display customer name and order date for all orders.
SELECT customers.customer_name, orders.order_date
FROM customers
INNER JOIN orders
ON orders.customer_id = customers.customer_id;
Q6.
Show customer name, product name, and quantity ordered.
SELECT customers.customer_name, products.product_name, orders.quantity
FROM customers
INNER JOIN orders ON customers.customer_id= orders.customer_id
INNER JOIN products ON orders.product_id = products.product_id;
Q7.
Display all customers who purchased a Laptop.
SELECT customers.customer_name
FROM customers
INNER JOIN orders ON customers.customer_id= orders.customer_id
INNER JOIN products ON orders.product_id = products.product_id
WHERE products.product_name = ‘Laptop’;
Q8.
Show total amount spent for each order.
(Hint: quantity × price)
SELECT orders.order_id, SUM(orders.quantity * products.price) AS total
FROM orders
INNER JOIN products ON orders.product_id = products.product_id
GROUP BY orders.order_id;
GROUP BY Questions
Q9.
Find total quantity ordered for each product.
SELECT products.product_name, SUM(orders.quantity) AS total_quantity
FROM orders
INNER JOIN products ON orders.product_id = products.product_id
GROUP BY products.product_name;
Q10.
Find total sales amount for each category.
SELECT products.category, SUM(orders.quantity * products.price) AS total_sales
FROM orders
INNER JOIN products ON orders.product_id = products.product_id
GROUP BY products.category;
Q11.
Find total number of orders placed by each customer.
SELECT customers.customer_name, COUNT(orders.order_id) AS total_orders
FROM orders
INNER JOIN customers ON customers.customer_id = orders.customer_id
GROUP BY customers.customer_name;
Q12.
Show average product price by category.
SELECT category, AVG(price) AS average_product_price
FROM products
GROUP BY category;
HAVING Questions
Q13.
Show categories where total sales amount is greater than 50000.
SELECT products.category, SUM(orders.quantity * products.price) AS total_sales
FROM orders
INNER JOIN products ON orders.product_id = products.product_id
GROUP BY products.category
HAVING SUM(orders.quantity * products.price)> 50000;
Q14.
Find customers who placed more than 2 orders.
SELECT customers.customer_name, COUNT(orders.order_id) AS total_orders
FROM orders
INNER JOIN customers ON customers.customer_id = orders.customer_id
GROUP BY customers.customer_name
HAVING COUNT(orders.order_id) > 2;
Q15.
Show products where total quantity sold is greater than 3.
SELECT products.product_name, SUM(orders.quantity) AS total_quantity
FROM orders
INNER JOIN products ON orders.product_id = products.product_id
GROUP BY products.product_name
HAVING SUM(orders.quantity) > 3;
RANK / DENSE_RANK Questions
Q16.
Rank products based on price (highest first).
Use:
● RANK()
● DENSE_RANK()
SELECT product_name, RANK() OVER(ORDER BY price DESC) FROM products;
SELECT product_name, DENSE_RANK() OVER(ORDER BY price DESC) FROM products;
Q17.
Find top 2 most expensive products.
SELECT product_name, price, price_rank
FROM (SELECT product_name, price,RANK() OVER (ORDER BY price DESC) AS
price_rank FROM products) ranked
WHERE price_rank <= 2;
Q18.
Rank customers based on total spending.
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

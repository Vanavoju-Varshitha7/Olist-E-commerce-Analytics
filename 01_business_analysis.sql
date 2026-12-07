use olist_analytics;

-- 1. Find the total number of orders in each order status.


select order_status, count(*) as total_orders
from orders
group by order_status;


-- 2. Find total orders, delivered orders, and delivered order percentage.

select count(*) as total_orders,
count(case WHEN order_status='delivered' then 1 end) as delivered_orders,
(count(case WHEN order_status='delivered' then 1 end)/count(*))*100.0 as delivered_order_percentage
from orders;

-- 3.Find each payment type, number of payment records, and total payment value.

desc order_payments;

select 
payment_type,count(*) as payment_records,
sum(payment_value) as total_payment_value
from order_payments
group by payment_type;


--  4.Calculate the total revenue generated from all orders.

SELECT
sum(payment_value) as total_revenue
from order_payments;



-- 5.Calculate the Average Order Value (AOV).
SELECT
    ROUND(
        SUM(price) / COUNT(DISTINCT order_id), 2
    ) AS average_order_value
FROM order_items;


-- 6.Find the number of orders placed in each month.
SELECT
    DATE_FORMAT(order_purchase_timestamp, '%Y-%m')
        AS purchase_month,
    COUNT(*) AS total_orders
FROM orders
GROUP BY purchase_month
ORDER BY purchase_month;

-- 7.Calculate monthly revenue
SELECT
    DATE_FORMAT(o.order_purchase_timestamp, '%Y-%m')
        AS purchase_month,
    ROUND(SUM(oi.price), 2) AS monthly_revenue
FROM orders o
JOIN order_items oi
    ON o.order_id = oi.order_id
GROUP BY purchase_month
ORDER BY purchase_month;



-- 8.Find the top 10 customer cities based on the number of orders

desc customers;


select 
c.customer_city,count(o.order_id) as total_orders
from orders o
join customers c
on o.customer_id=c.customer_id
group by c.customer_city
order by count(o.order_id) desc limit 10;


-- 9.Find the top 10 product categories based on total sales

desc products;

select * from products limit 10;
select * from order_items limit 10;
desc order_items;

SELECT
p.product_category_name,sum(o.price) as total_sales
from order_items o
join products p
on o.product_id=p.product_id
group by p.product_category_name
order by total_sales desc limit 10;


-- 10.Find the top 10 sellers based on total sales revenue.

select seller_id,sum(price) as total_sales_revenue
from order_items
group by seller_id
order by total_sales_revenue desc limit 10;




-- 11	Find customers who have placed more than one order.

desc customers;
desc orders;

select c.customer_unique_id,count(o.order_id) as total_orders

from  orders o
join customers c
on o.customer_id=c.customer_id

group by c.customer_unique_id
having total_orders > 1;

-- 12.Calculate average delivery time in days
SELECT
    ROUND(
        AVG(DATEDIFF(
            order_delivered_customer_date,
            order_purchase_timestamp
        )), 2
    ) AS average_delivery_days
FROM orders
WHERE order_status = 'delivered'
AND order_delivered_customer_date IS NOT NULL;

-- 13.Find orders delivered later than the estimated delivery date.
SELECT
    order_id,
    order_delivered_customer_date,
    order_estimated_delivery_date,
    DATEDIFF(
        order_delivered_customer_date,
        order_estimated_delivery_date
    ) AS delay_days
FROM orders
WHERE order_status = 'delivered'
AND order_delivered_customer_date >
    order_estimated_delivery_date;




-- 14	Find the distribution of customer review scores (1 to 5).

desc order_reviews;

select review_score,count(review_score)
from order_reviews
group by review_score
order by review_score desc;


-- 15	Calculate the average review score for each product category.

desc order_reviews;

desc order_items;

desc products;


SELECT
p.product_category_name,avg(r.review_score) as average_review_score
from order_reviews r 
join order_items i
join products p
on r.order_id=i.order_id
and i.product_id=p.product_id
group by p.product_category_name
order by average_review_score desc;



-- 16	Calculate the percentage of canceled orders out of total orders.

desc orders;

SELECT
(count(case when order_status='canceled' then 1 end) /count(*))*100 as canceled_percentage
from orders;



-- Part3:RFM Customer Analysis



-- 17. Find the last purchase date for every customer.

SELECT
    c.customer_unique_id,
    MAX(o.order_purchase_timestamp) AS last_purchase_date
FROM orders o
JOIN customers c
    ON o.customer_id = c.customer_id
WHERE o.order_status = 'delivered'
GROUP BY c.customer_unique_id;



-- --18. Calculate recency for every customer in days.
-- Recency means how many days have passed since the customer's last purchase.

-- We'll use the latest purchase date in the dataset as our analysis reference date, plus one day.


WITH last_purchase AS (
    SELECT
        c.customer_unique_id,
        MAX(o.order_purchase_timestamp) AS last_purchase_date
    FROM orders o
    JOIN customers c
        ON o.customer_id = c.customer_id
    WHERE o.order_status = 'delivered'
    GROUP BY c.customer_unique_id
)
SELECT
    customer_unique_id,
    DATEDIFF(
        (SELECT MAX(order_purchase_timestamp)
         FROM orders
         WHERE order_status = 'delivered'),
        last_purchase_date
    ) AS recency
FROM last_purchase;


-- 19. Calculate purchase frequency for every customer.
-- Frequency means the total number of completed orders placed by a customer.

SELECT
    c.customer_unique_id,
    COUNT(DISTINCT o.order_id) AS frequency
FROM orders o
JOIN customers c
    ON o.customer_id = c.customer_id
WHERE o.order_status = 'delivered'
GROUP BY c.customer_unique_id;



-- 20. Calculate monetary value for every customer.
-- Monetary means how much money a customer spent.
-- Here monetary value is based on item prices, excluding freight charges.

SELECT
    c.customer_unique_id,
    ROUND(SUM(oi.price), 2) AS monetary
FROM orders o
JOIN customers c
    ON o.customer_id = c.customer_id
JOIN order_items oi
    ON o.order_id = oi.order_id
WHERE o.order_status = 'delivered'
GROUP BY c.customer_unique_id;



-- 21. Assign R, F and M scores to customers.
-- We'll assign scores from 1 to 5.
-- - Recency: lower days = higher score.
-- - Frequency: more orders = higher score.
-- - Monetary: more spending = higher score.

WITH rfm AS (
    SELECT
        c.customer_unique_id,
        DATEDIFF(
            (SELECT MAX(order_purchase_timestamp)
             FROM orders
             WHERE order_status = 'delivered'),
            MAX(o.order_purchase_timestamp)
        ) AS recency,
        COUNT(DISTINCT o.order_id) AS frequency,
        SUM(oi.price) AS monetary
    FROM orders o
    JOIN customers c
        ON o.customer_id = c.customer_id
    JOIN order_items oi
        ON o.order_id = oi.order_id
    WHERE o.order_status = 'delivered'
    GROUP BY c.customer_unique_id
)
SELECT
    customer_unique_id,
    recency,
    frequency,
    ROUND(monetary, 2) AS monetary,
    NTILE(5) OVER (ORDER BY recency DESC) AS R_score,
    NTILE(5) OVER (ORDER BY frequency ASC) AS F_score,
    NTILE(5) OVER (ORDER BY monetary ASC) AS M_score
FROM rfm;





-- 22. Identify high-value customers using RFM scores.
-- We'll use a combined RFM score of 12 or higher as an example threshold.

WITH rfm AS (
    SELECT
        c.customer_unique_id,
        DATEDIFF(
            (SELECT MAX(order_purchase_timestamp)
             FROM orders
             WHERE order_status = 'delivered'),
            MAX(o.order_purchase_timestamp)
        ) AS recency,
        COUNT(DISTINCT o.order_id) AS frequency,
        SUM(oi.price) AS monetary
    FROM orders o
    JOIN customers c
        ON o.customer_id = c.customer_id
    JOIN order_items oi
        ON o.order_id = oi.order_id
    WHERE o.order_status = 'delivered'
    GROUP BY c.customer_unique_id
),
scores AS (
    SELECT
        *,
        NTILE(5) OVER (ORDER BY recency DESC) AS R_score,
        NTILE(5) OVER (ORDER BY frequency ASC) AS F_score,
        NTILE(5) OVER (ORDER BY monetary ASC) AS M_score
    FROM rfm
)
SELECT *
FROM scores
WHERE R_score + F_score + M_score >= 12;



-- 23. Identify customers who have not purchased recently.
-- Here, we'll define not recently as no delivered purchase in the last 180 days relative to the dataset reference date.

WITH last_purchase AS (
    SELECT
        c.customer_unique_id,
        MAX(o.order_purchase_timestamp) AS last_purchase_date
    FROM orders o
    JOIN customers c
        ON o.customer_id = c.customer_id
    WHERE o.order_status = 'delivered'
    GROUP BY c.customer_unique_id
)
SELECT *
FROM last_purchase
WHERE DATEDIFF(
    (SELECT MAX(order_purchase_timestamp)
     FROM orders
     WHERE order_status = 'delivered'),
    last_purchase_date
) > 180;




desc orders;
desc customers;


 


-- Part 4: Cohort analysis (Tasks 24–29)


-- Task 24 – First purchase month per customer



SELECT
    c.customer_unique_id,
    MIN(o.order_purchase_timestamp) AS first_purchase_date
FROM orders o
JOIN customers c
    ON o.customer_id = c.customer_id
WHERE o.order_status = 'delivered'
GROUP BY c.customer_unique_id;


-- Task 25 – Assign monthly cohorts


SELECT
    c.customer_unique_id,
    DATE_FORMAT(
        MIN(o.order_purchase_timestamp), '%Y-%m'
    ) AS cohort_month
FROM orders o
JOIN customers c
    ON o.customer_id = c.customer_id
WHERE o.order_status = 'delivered'
GROUP BY c.customer_unique_id;


-- Task 26 – Customer count per cohort



WITH cohorts AS (
    SELECT
        c.customer_unique_id,
        DATE_FORMAT(
            MIN(o.order_purchase_timestamp), '%Y-%m'
        ) AS cohort_month
    FROM orders o
    JOIN customers c
        ON o.customer_id = c.customer_id
    WHERE o.order_status = 'delivered'
    GROUP BY c.customer_unique_id
)
SELECT
    cohort_month,
    COUNT(*) AS customer_count
FROM cohorts
GROUP BY cohort_month
ORDER BY cohort_month;


-- Task 27 – Returning customers in later months


WITH customer_activity AS (
    SELECT DISTINCT
        c.customer_unique_id,
        DATE_FORMAT(o.order_purchase_timestamp, '%Y-%m') AS activity_month
    FROM orders o
    JOIN customers c
        ON o.customer_id = c.customer_id
    WHERE o.order_status = 'delivered'
),
cohorts AS (
    SELECT
        customer_unique_id,
        MIN(activity_month) AS cohort_month
    FROM customer_activity
    GROUP BY customer_unique_id
)
SELECT
    a.activity_month,
    co.cohort_month,
    COUNT(DISTINCT a.customer_unique_id) AS returning_customers
FROM customer_activity a
JOIN cohorts co
    ON a.customer_unique_id = co.customer_unique_id
WHERE a.activity_month > co.cohort_month
GROUP BY co.cohort_month, a.activity_month
ORDER BY co.cohort_month, a.activity_month;


-- Task 28 – Monthly customer retention percentage


WITH customer_activity AS (
    SELECT DISTINCT
        c.customer_unique_id,
        DATE_FORMAT(o.order_purchase_timestamp, '%Y-%m') AS activity_month
    FROM orders o
    JOIN customers c
        ON o.customer_id = c.customer_id
    WHERE o.order_status = 'delivered'
),
cohorts AS (
    SELECT
        customer_unique_id,
        MIN(activity_month) AS cohort_month
    FROM customer_activity
    GROUP BY customer_unique_id
),
cohort_size AS (
    SELECT
        cohort_month,
        COUNT(*) AS total_customers
    FROM cohorts
    GROUP BY cohort_month
)
SELECT
    co.cohort_month,
    a.activity_month,
    COUNT(DISTINCT a.customer_unique_id) AS active_customers,
    ROUND(
        COUNT(DISTINCT a.customer_unique_id)
        * 100.0 / cs.total_customers, 2
    ) AS retention_percentage
FROM customer_activity a
JOIN cohorts co
    ON a.customer_unique_id = co.customer_unique_id
JOIN cohort_size cs
    ON co.cohort_month = cs.cohort_month
GROUP BY
    co.cohort_month,
    a.activity_month,
    cs.total_customers
ORDER BY co.cohort_month, a.activity_month;


-- Task 29 – Cohort retention table


WITH customer_activity AS (
    SELECT DISTINCT
        c.customer_unique_id,
        DATE_FORMAT(o.order_purchase_timestamp, '%Y-%m') AS activity_month
    FROM orders o
    JOIN customers c
        ON o.customer_id = c.customer_id
    WHERE o.order_status = 'delivered'
),
cohorts AS (
    SELECT
        customer_unique_id,
        MIN(activity_month) AS cohort_month
    FROM customer_activity
    GROUP BY customer_unique_id
),
cohort_size AS (
    SELECT
        cohort_month,
        COUNT(*) AS total_customers
    FROM cohorts
    GROUP BY cohort_month
),
cohort_activity AS (
    SELECT
        co.cohort_month,
        a.activity_month,
        TIMESTAMPDIFF(
            MONTH,
            STR_TO_DATE(CONCAT(co.cohort_month, '-01'), '%Y-%m-%d'),
            STR_TO_DATE(CONCAT(a.activity_month, '-01'), '%Y-%m-%d')
        ) AS month_number,
        COUNT(DISTINCT a.customer_unique_id) AS active_customers
    FROM customer_activity a
    JOIN cohorts co
        ON a.customer_unique_id = co.customer_unique_id
    GROUP BY
        co.cohort_month,
        a.activity_month
)
SELECT
    ca.cohort_month,
    ca.month_number,
    ca.active_customers,
    cs.total_customers,
    ROUND(
        ca.active_customers * 100.0 / cs.total_customers, 2
    ) AS retention_percentage
FROM cohort_activity ca
JOIN cohort_size cs
    ON ca.cohort_month = cs.cohort_month
ORDER BY ca.cohort_month, ca.month_
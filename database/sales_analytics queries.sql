/* --------------------------------------------------
   Data Preview
-------------------------------------------------- */

SELECT TOP 15 *
FROM sales_data;


/* --------------------------------------------------
   Overall Sales Metrics
-------------------------------------------------- */

-- Total revenue across all sales
SELECT 
    SUM(quantity * price) AS total_revenue
FROM sales_data;

-- Total number of transactions
SELECT 
    COUNT(*) AS total_transactions
FROM sales_data;

-- Total quantity of items sold
SELECT 
    SUM(quantity) AS total_quantity_sold
FROM sales_data;


/* --------------------------------------------------
   Revenue Breakdown
-------------------------------------------------- */

-- Revenue by product category
SELECT 
    category,
    SUM(quantity * price) AS total_revenue
FROM sales_data
GROUP BY category
ORDER BY total_revenue DESC;

-- Revenue by region
SELECT
    region,
    SUM(quantity * price) AS total_revenue
FROM sales_data
GROUP BY region
ORDER BY total_revenue DESC;

-- Revenue by product
SELECT 
    product_name,
    SUM(quantity * price) AS total_revenue
FROM sales_data
GROUP BY product_name
ORDER BY total_revenue DESC;


/* --------------------------------------------------
   Time-Based Analysis
-------------------------------------------------- */

-- Monthly revenue trend
SELECT
    FORMAT(date, 'yyyy-MM') AS year_month,
    SUM(quantity * price) AS total_revenue
FROM sales_data
GROUP BY FORMAT(date, 'yyyy-MM')
ORDER BY year_month;

-- Monthly revenue by category
SELECT
    FORMAT(date, 'yyyy-MM') AS year_month,
    category,
    SUM(quantity * price) AS total_revenue
FROM sales_data
GROUP BY FORMAT(date, 'yyyy-MM'), category
ORDER BY year_month, category;


/* --------------------------------------------------
   Customer Revenue Analysis
-------------------------------------------------- */

-- Total revenue per customer
SELECT
    customer_id,
    customer_name,
    SUM(quantity * price) AS total_revenue
FROM sales_data
GROUP BY customer_id, customer_name
ORDER BY total_revenue DESC;

-- Top 10 customers by revenue
SELECT TOP 10
    customer_id,
    customer_name,
    SUM(quantity * price) AS total_revenue
FROM sales_data
GROUP BY customer_id, customer_name
ORDER BY total_revenue DESC;

-- Average order value (AOV) per customer
SELECT 
    customer_id,
    customer_name,
    SUM(quantity * price) / COUNT(DISTINCT sale_id) AS avg_order_value
FROM sales_data
GROUP BY customer_id, customer_name
ORDER BY avg_order_value DESC;


/* --------------------------------------------------
   Advanced Product & Revenue Analysis
-------------------------------------------------- */

-- Top 5 products by revenue within each category
WITH product_revenue AS (
    -- Revenue per product within each category
    SELECT
        category,
        product_id,
        product_name,
        SUM(quantity * price) AS total_revenue
    FROM sales_data
    GROUP BY category, product_id, product_name
),
ranked_products AS (
    -- Rank products within each category by revenue
    SELECT
        category,
        product_id,
        product_name,
        total_revenue,
        ROW_NUMBER() OVER (
            PARTITION BY category
            ORDER BY total_revenue DESC
        ) AS rn
    FROM product_revenue
)
-- Keep only the top 5 products per category
SELECT
    category,
    product_id,
    product_name,
    total_revenue
FROM ranked_products
WHERE rn <= 5
ORDER BY category, total_revenue DESC;


-- Percentage contribution of each category to total revenue
WITH category_revenue AS (
    SELECT
        category,
        SUM(quantity * price) AS category_revenue
    FROM sales_data
    GROUP BY category
)
SELECT 
    category,
    category_revenue,
    ROUND(
        (category_revenue / SUM(category_revenue) OVER ()) * 100,
        2
    ) AS percentage_of_total_revenue
FROM category_revenue
ORDER BY percentage_of_total_revenue DESC;

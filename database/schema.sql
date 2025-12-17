CREATE DATABASE SalesAnalytics;
GO
USE SalesAnalytics;

CREATE TABLE sales_data (
    sale_id INT,
    date DATE,
    product_id INT,
    product_name NVARCHAR(255),
    category NVARCHAR(255),
    quantity INT,
    price FLOAT,
    customer_id INT,
    customer_name NVARCHAR(255),
    region NVARCHAR(255)
);
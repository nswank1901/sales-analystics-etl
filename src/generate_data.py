import pandas as pd
import numpy as np
from faker import Faker
import random
from datetime import datetime, timedelta

fake = Faker()

# Parameters for synthetic dataset
NUM_CUSTOMERS = 100
NUM_PRODUCTS = 30
NUM_SALES = 1000

def generate_products():
    categories = ["Electronics", "Clothing", "Home", "Sports", "Toys"]
    products = []
    product_names_by_category = {
    "Electronics": [
        "Wireless Mouse",
        "Gaming Keyboard",
        "4K Monitor",
        "Bluetooth Speaker",
        "Noise Cancelling Headphones",
        "Portable Power Bank",
        "USB-C Charger",
        "Smart LED Bulb",
        "Portable SSD",
        "Webcam HD Pro"
    ],
    "Clothing": [
        "Cotton T-Shirt",
        "Denim Jeans",
        "Winter Jacket",
        "Athletic Hoodie",
        "Running Shoes",
        "Baseball Cap",
        "Flannel Shirt",
        "Summer Dress",
        "Wool Sweater",
        "Cargo Shorts"
    ],
    "Home": [
        "Stainless Steel Cookware Set",
        "Memory Foam Pillow",
        "Air Purifier",
        "Electric Kettle",
        "Throw Blanket",
        "Ceramic Vase",
        "Nonstick Frying Pan",
        "Dish Drying Rack",
        "Floor Lamp",
        "Bath Towel Set"
    ],
    "Sports": [
        "Basketball",
        "Soccer Ball",
        "Yoga Mat",
        "Resistance Bands",
        "Running Backpack",
        "Tennis Racket",
        "Cycling Gloves",
        "Baseball Bat",
        "Camping Tent",
        "Sports Water Bottle"
    ],
    "Toys": [
        "Building Block Set",
        "Remote Control Car",
        "Action Figure",
        "Puzzle 500 Pieces",
        "Doll House",
        "Plush Teddy Bear",
        "Educational Tablet",
        "Train Set",
        "Water Gun",
        "Board Game Classic"
    ]
}


    for product_id in range(1, NUM_PRODUCTS + 1):
        category = random.choice(categories)
        name = random.choice(product_names_by_category[category])
        products.append({
            "product_id": product_id,
            "product_name": name,
            "category": category,
            "price": round(random.uniform(5.0, 200.0), 2)
        })

    return pd.DataFrame(products)


def generate_customers():
    customers = []
    
    for customer_id in range(1, NUM_CUSTOMERS + 1):
        customers.append({
            "customer_id": customer_id,
            "customer_name": fake.name(),
            "region": fake.state()
        })
    
    return pd.DataFrame(customers)


def generate_sales(products, customers):
    sales = []

    for sale_id in range(1, NUM_SALES + 1):
        product = products.sample(1).iloc[0]
        customer = customers.sample(1).iloc[0]

        sales.append({
            "sale_id": sale_id,
            "date": fake.date_between(start_date="-1y", end_date="today"),
            "product_id": product["product_id"],
            "customer_id": customer["customer_id"],
            "quantity": random.randint(1, 10),
            "price": product["price"]
        })

    return pd.DataFrame(sales)


def main():
    products_df = generate_products()
    customers_df = generate_customers()
    sales_df = generate_sales(products_df, customers_df)

    products_df.to_csv("data/raw/products.csv", index=False)
    customers_df.to_csv("data/raw/customers.csv", index=False)
    sales_df.to_csv("data/raw/sales.csv", index=False)

    print("Data generated successfully!")


if __name__ == "__main__":
    main()

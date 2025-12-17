import pandas as pd
import os

def extract_data():
    # products_df = pd.read_csv("data/raw/products.csv")
    # customers_df = pd.read_csv("data/raw/customers.csv")
    # sales_df = pd.read_csv("data/raw/sales.csv")
    
    """Load raw CSV files using absolute paths based on project structure."""
    
    base_path = os.path.dirname(os.path.dirname(__file__)) # root folder
    
    sales_path = os.path.join(base_path, "data", "raw", "sales.csv")
    products_path = os.path.join(base_path, "data", "raw", "products.csv")
    customers_path = os.path.join(base_path, "data", "raw", "customers.csv")
    
    sales = pd.read_csv(sales_path)
    products = pd.read_csv(products_path)
    customers = pd.read_csv(customers_path) 
    
    return sales, products, customers

if __name__ == "__main__":
    sales, products, customers = extract_data()
    print("Extracted Products:")
    print(products.head())
    print("\nExtracted Customers:")
    print(customers.head())
    print("\nExtracted Sales:")
    print(sales.head())
import pandas as pd
from src.extract import extract_data

def clean_and_transform():
    # Load raw data
    sales, products, customers = extract_data()
    
    # Remove duplicates
    sales.drop_duplicates(inplace=True)
    products.drop_duplicates(inplace=True)
    customers.drop_duplicates(inplace=True)
    
    # Convert date column to datetime format
    sales['date'] = pd.to_datetime(sales['date'], errors='coerce')
    
    # Merging
    merged_df = (
        sales
        .merge(products, on="product_id", how="left")
        .merge(customers, on="customer_id", how="left")
    )
    # print("\n--- DEBUG: Before Cleanup ---")
    # print(merged_df.columns.tolist())

    # Cleanup: remove duplicate price column and normalize name
    if "price_y" in merged_df.columns:
        merged_df.drop(columns=["price_y"], inplace=True)
    if "price_x" in merged_df.columns:
        merged_df.rename(columns={"price_x": "price"}, inplace=True)

    # print("\n--- DEBUG: After Cleanup ---")
    # print(merged_df.columns.to_list())

    # print("\n--- DEBUG: First row ---")
    # print(merged_df.head(1).T)
    
    return merged_df

if __name__ == "__main__":
    df = clean_and_transform()
    print("Merged + Cleaned Data Preview: ")
    print(df.head())
    print("\nDataset Shape: ", df.shape)
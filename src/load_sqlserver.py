import pyodbc
from src.transform import clean_and_transform

print("DEBUG: File is executing")
def load_to_sql_server():
    print("DEBUG: Function is called")
    df = clean_and_transform()
    
    # Connection to SQL Server Express
    conn = pyodbc.connect(
        "Driver={ODBC Driver 17 for SQL Server};"
        "Server=localhost\\SQLEXPRESS;"
        "Database=SalesAnalytics;"
        "Trusted_Connection=yes;"
        "Encrypt=no;"
    )
    
    cursor = conn.cursor()
    
    # Clear table first so repeated runs don't duplicate data
    cursor.execute("DELETE FROM sales_data")
    
    print("DEBUG: DataFrame columns & dtypes: ")
    print(df.dtypes)
    
    print("\nDEBUG: First row as a tuple: ")
    print(tuple(df.iloc[0]))
    
    for _, row in df.iterrows():
        cursor.execute("""
            INSERT INTO sales_data (
                sale_id,
                date,
                product_id,
                customer_id,
                quantity,
                price,
                product_name,
                category,
                customer_name,
                region
            )
            VALUES (?,?,?,?,?,?,?,?,?,?)
        """, tuple(row)) 
    conn.commit()
    conn.close()
    
    print("Data successfully loaded into SQL Server.")
    
if __name__ == "__main__":
    load_to_sql_server()
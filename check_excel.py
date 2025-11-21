import pandas as pd

# Check the structure of the existing Excel file
try:
    df = pd.read_excel('recipients.xlsx', engine='openpyxl')
    print("Excel file structure:")
    print("Columns:", df.columns.tolist())
    print("\nFirst few rows:")
    print(df.head())
except Exception as e:
    print(f"Error reading Excel file: {e}")
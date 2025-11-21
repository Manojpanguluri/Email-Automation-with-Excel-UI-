import pandas as pd
from datetime import datetime
import os

# Test Excel functionality
def test_excel_functionality():
    # Create a test DataFrame
    data = {
        'Name': ['John Doe', 'Jane Smith'],
        'Email': ['john.doe@example.com', 'jane.smith@example.com'],
        'Status': ['', ''],
        'Sent Date': ['', '']
    }
    df = pd.DataFrame(data)
    
    # Save to Excel
    df.to_excel('test_emails.xlsx', index=False)
    print("Test Excel file created successfully!")
    
    # Read the Excel file
    df_read = pd.read_excel('test_emails.xlsx')
    print("Excel file read successfully!")
    print(df_read)
    
    # Update a row
    df_read.at[0, 'Status'] = 'Sent'
    df_read.at[0, 'Sent Date'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # Save updated data
    df_read.to_excel('test_emails.xlsx', index=False)
    print("Excel file updated successfully!")
    
    # Read updated file
    df_updated = pd.read_excel('test_emails.xlsx')
    print("Updated Excel file:")
    print(df_updated)
    
    # Clean up
    if os.path.exists('test_emails.xlsx'):
        os.remove('test_emails.xlsx')
        print("Test file cleaned up!")

if __name__ == "__main__":
    test_excel_functionality()
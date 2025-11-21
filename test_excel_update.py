import pandas as pd
from datetime import datetime
import os

def update_excel_status(file_path, row_index, status="Sent"):
    """Update Excel file with sent status and timestamp"""
    try:
        # Load the Excel file
        df = pd.read_excel(file_path, engine='openpyxl')
        
        # Update the specified row
        df.at[row_index, "Status"] = status
        df.at[row_index, "Sent Date"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Save the updated file
        df.to_excel(file_path, index=False, engine='openpyxl')
        
        print(f"Updated row {row_index} with status '{status}' and timestamp")
        return True
    except Exception as e:
        print(f"Error updating Excel file: {e}")
        return False

if __name__ == "__main__":
    print("Excel File Update Test")
    print("=" * 25)
    
    # Create test data
    data = {
        'Name': ['John Doe', 'Jane Smith', 'Bob Johnson'],
        'Email': ['john.doe@example.com', 'jane.smith@example.com', 'bob.johnson@example.com'],
        'Status': ['', '', ''],
        'Sent Date': ['', '', '']
    }
    
    df = pd.DataFrame(data)
    test_file = 'test_recipients.xlsx'
    df.to_excel(test_file, index=False)
    print(f"Created {test_file} file")
    
    # Test updating status
    print("\nTesting update functionality...")
    if update_excel_status(test_file, 0):
        print("Update successful!")
    else:
        print("Update failed!")
    
    # Clean up test file
    if os.path.exists(test_file):
        os.remove(test_file)
        print(f"\nCleaned up test file: {test_file}")
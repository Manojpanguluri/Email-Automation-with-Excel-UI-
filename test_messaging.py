#!/usr/bin/env python3
"""
Test script to demonstrate improved messaging functionality
"""

import pandas as pd
from datetime import datetime

def create_test_data():
    """Create test data similar to the application"""
    data = {
        'Name': ['John Doe', 'Jane Smith', 'Bob Johnson'],
        'Email': ['john.doe@example.com', 'jane.smith@example.com', 'bob.johnson@example.com'],
        'Status': ['', '', ''],
        'Sent Date': ['', '', ''],
        'Sender Email': ['sender@company.com', 'sender@company.com', 'sender@company.com']
    }
    return pd.DataFrame(data)

def mark_as_sent(df, row_index):
    """Mark an email as sent and update timestamp"""
    df.at[row_index, "Status"] = "Sent"
    df.at[row_index, "Sent Date"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    name = df.iloc[row_index]['Name']
    print(f"✅ Email to {name} has been marked as sent!")
    print(f"   Timestamp: {df.iloc[row_index]['Sent Date']}")
    print(f"   Outlook.com has been opened with pre-filled email details.")
    print(f"   Please log in to your Outlook account to send the email.")

def main():
    print("Improved Messaging Demo")
    print("=" * 30)
    
    # Create test data
    df = create_test_data()
    print("Initial data:")
    print(df.to_string(index=False))
    
    print("\n" + "-" * 50)
    
    # Send email to first recipient and mark as sent
    print("\nSending email to first recipient...")
    mark_as_sent(df, 0)
    
    print("\nUpdated data:")
    print(df.to_string(index=False))
    
    print("\n" + "-" * 50)
    
    # Send email to second recipient and mark as sent
    print("\nSending email to second recipient...")
    mark_as_sent(df, 1)
    
    print("\nFinal data:")
    print(df.to_string(index=False))
    
    print("\n✅ The application now provides clear success messages when emails are sent.")
    print("   Users can easily see when emails have been marked as sent.")

if __name__ == "__main__":
    main()
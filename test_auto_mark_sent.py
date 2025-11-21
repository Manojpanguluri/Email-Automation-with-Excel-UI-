#!/usr/bin/env python3
"""
Test script to demonstrate automatic marking as sent functionality
"""

import pandas as pd
from datetime import datetime
import webbrowser
import urllib.parse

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
    print(f"Email to {df.iloc[row_index]['Name']} marked as sent at {df.iloc[row_index]['Sent Date']}")

def send_email_and_mark_sent(df, row_index):
    """Send email and automatically mark as sent"""
    name = df.iloc[row_index]['Name']
    email = df.iloc[row_index]['Email']
    
    print(f"Preparing to send email to {name} ({email})")
    
    # Create email content
    subject = "Test Subject"
    body = f"Dear {name},\\n\\nThis is a test email body."
    
    # Encode for URL
    encoded_subject = urllib.parse.quote(subject)
    encoded_body = urllib.parse.quote(body)
    
    # Create Outlook.com compose link
    outlook_link = f"https://outlook.live.com/mail/0/deeplink/compose?to={email}&subject={encoded_subject}&body={encoded_body}"
    
    # Open Outlook.com (in a real application, this would open in the browser)
    print(f"Opening Outlook.com with link: {outlook_link}")
    
    # Automatically mark as sent
    mark_as_sent(df, row_index)
    
    return outlook_link

def main():
    print("Automatic Mark as Sent Demo")
    print("=" * 30)
    
    # Create test data
    df = create_test_data()
    print("Initial data:")
    print(df.to_string(index=False))
    
    print("\n" + "-" * 50)
    
    # Send email to first recipient and mark as sent
    print("\nSending email to first recipient...")
    link = send_email_and_mark_sent(df, 0)
    
    print("\nUpdated data:")
    print(df.to_string(index=False))
    
    print("\n" + "-" * 50)
    
    # Send email to second recipient and mark as sent
    print("\nSending email to second recipient...")
    link = send_email_and_mark_sent(df, 1)
    
    print("\nFinal data:")
    print(df.to_string(index=False))
    
    print("\nThe application now automatically marks emails as sent when the 'Send Email' button is clicked.")
    print("Users no longer need to confirm marking as sent separately.")

if __name__ == "__main__":
    main()
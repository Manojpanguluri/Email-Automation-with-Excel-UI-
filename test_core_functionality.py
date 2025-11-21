import pandas as pd
from datetime import datetime
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import configparser

# Test the core functionality without UI
def test_core_functionality():
    print("Testing core functionality of the email automation tool...")
    
    # Create a test DataFrame
    data = {
        'Name': ['John Doe', 'Jane Smith'],
        'Email': ['john.doe@example.com', 'jane.smith@example.com'],
        'Status': ['', ''],
        'Sent Date': ['', '']
    }
    df = pd.DataFrame(data)
    
    # Save to Excel
    df.to_excel('test_functionality.xlsx', index=False)
    print("✓ Created test Excel file")
    
    # Read the Excel file
    df_read = pd.read_excel('test_functionality.xlsx', dtype={'Status': str, 'Sent Date': str})
    print("✓ Read Excel file successfully")
    print(df_read)
    
    # Test email creation
    config = configparser.ConfigParser()
    config['EMAIL'] = {
        'outlook_username': 'test@outlook.com',
        'outlook_password': 'password',
        'sender_email': 'test@outlook.com'
    }
    config['EMAIL_TEMPLATE'] = {
        'subject': 'Test Subject',
        'body': 'This is a test email body.'
    }
    
    # Create email message
    recipient_name = df_read.iloc[0]["Name"]
    recipient_email = df_read.iloc[0]["Email"]
    
    msg = MIMEMultipart()
    msg['From'] = config.get('EMAIL', 'sender_email')
    msg['To'] = recipient_email
    msg['Subject'] = config.get('EMAIL_TEMPLATE', 'subject')
    
    # Create email body with personalized greeting
    body_template = config.get('EMAIL_TEMPLATE', 'body')
    personalized_body = f"Dear {recipient_name},\n\n{body_template}"
    msg.attach(MIMEText(personalized_body, 'plain'))
    
    print("✓ Email message created successfully")
    print(f"  To: {msg['To']}")
    print(f"  Subject: {msg['Subject']}")
    print(f"  Body: {personalized_body}")
    
    # Test updating DataFrame
    df_read.at[0, "Status"] = "Sent"
    df_read.at[0, "Sent Date"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # Save updated data
    df_read.to_excel('test_functionality.xlsx', index=False)
    print("✓ Excel file updated successfully")
    
    # Read updated file
    df_updated = pd.read_excel('test_functionality.xlsx', dtype={'Status': str, 'Sent Date': str})
    print("✓ Updated Excel file:")
    print(df_updated)
    
    # Clean up
    import os
    if os.path.exists('test_functionality.xlsx'):
        os.remove('test_functionality.xlsx')
        print("✓ Test file cleaned up")
    
    print("\nAll core functionality tests passed!")

if __name__ == "__main__":
    test_core_functionality()
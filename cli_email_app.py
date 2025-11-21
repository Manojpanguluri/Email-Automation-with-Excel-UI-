#!/usr/bin/env python3
"""
Command-line Email Automation Tool
Sends personalized emails to recipients listed in an Excel or CSV file
"""

import pandas as pd
from datetime import datetime
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import configparser
import os
import sys

def load_config():
    """Load email configuration from config.ini"""
    config = configparser.ConfigParser()
    config.read('config.ini')
    return config

def load_data(file_path):
    """Load recipient data from Excel or CSV file"""
    try:
        # Try to determine the engine based on file extension
        if file_path.endswith('.xlsx'):
            df = pd.read_excel(file_path, engine='openpyxl')
        else:
            df = pd.read_csv(file_path)
        # Ensure required columns exist
        required_columns = ["Name", "Email", "Status", "Sent Date", "Sender Email", "Email Subject", "Email Body Preview", "Actual Sender"]
        for col in required_columns:
            if col not in df.columns:
                df[col] = ""
        return df
    except Exception as e:
        print(f"Error loading data file: {e}")
        return None

def send_email(config, recipient_name, recipient_email, sender_email, subject, body_template):
    """Send a personalized email via Outlook SMTP"""
    try:
        # Use provided sender email or fallback to config
        if not sender_email:
            sender_email = config.get('EMAIL', 'sender_email')
        
        # Create message
        msg = MIMEMultipart()
        msg['From'] = sender_email
        msg['To'] = recipient_email
        msg['Subject'] = subject
        
        # Create personalized body
        personalized_body = f"Dear {recipient_name},\n\n{body_template}"
        msg.attach(MIMEText(personalized_body, 'plain'))
        
        # Connect to Outlook SMTP
        server = smtplib.SMTP('smtp.office365.com', 587)
        server.starttls()
        server.login(sender_email, config.get('EMAIL', 'outlook_password'))
        
        # Send email
        server.send_message(msg)
        server.quit()
        
        return True
    except Exception as e:
        print(f"Error sending email to {recipient_name} ({recipient_email}): {e}")
        return False

def update_data(df, file_path, index, status="Sent"):
    """Update data file with sent status and timestamp"""
    try:
        # Get email details
        name = df.iloc[index]["Name"]
        sender_email = df.iloc[index]["Sender Email"]
        
        df.at[index, "Status"] = status
        df.at[index, "Sent Date"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Save based on file extension
        if file_path.endswith('.xlsx'):
            df.to_excel(file_path, index=False)
        else:
            df.to_csv(file_path, index=False)
        return True
    except Exception as e:
        print(f"Error updating data file: {e}")
        return False

def send_all_emails(file_path):
    """Send emails to all recipients in the data file"""
    # Load configuration
    config = load_config()
    if not config:
        print("Error: Could not load configuration file (config.ini)")
        return False
    
    # Load data
    df = load_data(file_path)
    if df is None:
        print("Error: Could not load data")
        return False
    
    # Get email template
    subject = config.get('EMAIL_TEMPLATE', 'subject', fallback='Test Subject')
    body_template = config.get('EMAIL_TEMPLATE', 'body', fallback='Test body')
    
    # Send emails
    sent_count = 0
    error_count = 0
    
    for index, row in df.iterrows():
        # Skip if already sent
        if row["Status"] == "Sent":
            continue
            
        name = row["Name"]
        email = row["Email"]
        sender_email = row["Sender Email"]
        
        print(f"Sending email to {name} ({email})...")
        
        # Send email
        if send_email(config, name, email, sender_email, subject, body_template):
            # Update data file
            if update_data(df, file_path, index):
                sent_count += 1
                print(f"  Email sent successfully to {name}")
            else:
                error_count += 1
                print(f"  Failed to update data file for {name}")
        else:
            error_count += 1
            print(f"  Failed to send email to {name}")
    
    print(f"\nSummary: {sent_count} emails sent successfully, {error_count} errors")
    return error_count == 0

def list_recipients(file_path):
    """List all recipients in the data file"""
    df = load_data(file_path)
    if df is not None:
        print("\nRecipients:")
        print(df[["Name", "Email", "Sender Email", "Status", "Sent Date"]].to_string(index=False))
    else:
        print("Error: Could not load data")

def main():
    if len(sys.argv) < 2:
        print("Email Automation Tool")
        print("Usage:")
        print("  python cli_email_app.py <data_file> list     - List all recipients")
        print("  python cli_email_app.py <data_file> send     - Send emails to all recipients")
        print("\nSupported file formats: Excel (.xlsx) and CSV (.csv)")
        print("Make sure to configure your Outlook credentials in config.ini")
        return
    
    file_path = sys.argv[1]
    
    if not os.path.exists(file_path):
        print(f"Error: File '{file_path}' not found")
        return
    
    if len(sys.argv) > 2:
        command = sys.argv[2].lower()
        if command == "list":
            list_recipients(file_path)
        elif command == "send":
            send_all_emails(file_path)
        else:
            print(f"Unknown command: {command}")
    else:
        # Default action: list recipients
        list_recipients(file_path)

if __name__ == "__main__":
    main()
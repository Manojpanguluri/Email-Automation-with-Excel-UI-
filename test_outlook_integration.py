#!/usr/bin/env python3
"""
Test script to demonstrate Outlook.com integration
"""

import webbrowser
import urllib.parse
import os

def load_email_credentials():
    """Load email credentials from .env file"""
    # Try to get environment variables (set manually or from .env file)
    email = os.getenv('OUTLOOK_EMAIL', 'your_outlook_email@outlook.com')
    password = os.getenv('OUTLOOK_PASSWORD', 'your_outlook_password')
    
    return email, password

def open_outlook_compose(recipient, subject, body):
    """Open Outlook.com with pre-filled email details"""
    # Encode subject and body for URL
    encoded_subject = urllib.parse.quote(subject)
    encoded_body = urllib.parse.quote(body)
    
    # Create Outlook.com compose link
    outlook_link = f"https://outlook.live.com/mail/0/deeplink/compose?to={recipient}&subject={encoded_subject}&body={encoded_body}"
    
    print(f"Opening Outlook.com with the following details:")
    print(f"Recipient: {recipient}")
    print(f"Subject: {subject}")
    print(f"Body: {body}")
    print(f"Link: {outlook_link}")
    
    # Open in default web browser
    try:
        webbrowser.open(outlook_link)
        print("\nSUCCESS: Outlook.com opened in your browser!")
        print("Please log in to your account to send the email.")
        return True
    except Exception as e:
        print(f"\nERROR: Failed to open browser: {e}")
        return False

def main():
    print("Outlook.com Integration Test")
    print("=" * 30)
    
    # Load credentials (for demonstration only - not used in actual implementation)
    email, password = load_email_credentials()
    print(f"Configured Email: {email}")
    print("(Note: Password is not displayed for security)")
    
    # Test with sample email
    recipient = "test@example.com"
    subject = "Test Email from Automation Tool"
    body = "Dear Test User,\n\nThis is a test email sent from the Email Automation tool.\n\nBest regards,\nYour Automation Tool"
    
    print("\nTesting Outlook.com integration...")
    success = open_outlook_compose(recipient, subject, body)
    
    if success:
        print("\nThe application will work similarly when you click 'Send Email' buttons.")
        print("It will open Outlook.com with pre-filled email details.")
        print("You will need to log in manually to send the email.")
    else:
        print("\nThere was an issue testing the integration.")
        print("Please check that you can open URLs in your browser.")

if __name__ == "__main__":
    main()
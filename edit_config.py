#!/usr/bin/env python3
"""
Configuration Editor for Email Automation Tool
"""

import configparser
import os

def edit_config():
    # Load existing config or create new one
    config = configparser.ConfigParser()
    config.read('config.ini')
    
    # Ensure sections exist
    if not config.has_section('EMAIL'):
        config.add_section('EMAIL')
    if not config.has_section('EMAIL_TEMPLATE'):
        config.add_section('EMAIL_TEMPLATE')
    
    print("Email Automation Tool - Configuration Editor")
    print("=" * 45)
    
    # Email settings
    print("\n1. Email Settings:")
    outlook_username = input(f"Outlook Username [{config.get('EMAIL', 'outlook_username', fallback='your_outlook_email@outlook.com')}]: ").strip()
    if outlook_username:
        config.set('EMAIL', 'outlook_username', outlook_username)
    elif not config.has_option('EMAIL', 'outlook_username'):
        config.set('EMAIL', 'outlook_username', 'your_outlook_email@outlook.com')
    
    outlook_password = input(f"Outlook Password [{config.get('EMAIL', 'outlook_password', fallback='your_outlook_password')}]: ").strip()
    if outlook_password:
        config.set('EMAIL', 'outlook_password', outlook_password)
    elif not config.has_option('EMAIL', 'outlook_password'):
        config.set('EMAIL', 'outlook_password', 'your_outlook_password')
    
    sender_email = input(f"Sender Email [{config.get('EMAIL', 'sender_email', fallback='your_outlook_email@outlook.com')}]: ").strip()
    if sender_email:
        config.set('EMAIL', 'sender_email', sender_email)
    elif not config.has_option('EMAIL', 'sender_email'):
        config.set('EMAIL', 'sender_email', 'your_outlook_email@outlook.com')
    
    sender_name = input(f"Sender Name [{config.get('EMAIL', 'sender_name', fallback='Your Name')}]: ").strip()
    if sender_name:
        config.set('EMAIL', 'sender_name', sender_name)
    elif not config.has_option('EMAIL', 'sender_name'):
        config.set('EMAIL', 'sender_name', 'Your Name')
    
    # Email template
    print("\n2. Email Template:")
    subject = input(f"Email Subject [{config.get('EMAIL_TEMPLATE', 'subject', fallback='Invitation to Our Upcoming Event')}]: ").strip()
    if subject:
        config.set('EMAIL_TEMPLATE', 'subject', subject)
    elif not config.has_option('EMAIL_TEMPLATE', 'subject'):
        config.set('EMAIL_TEMPLATE', 'subject', 'Invitation to Our Upcoming Event')
    
    print(f"Current body template:")
    current_body = config.get('EMAIL_TEMPLATE', 'body', fallback='')
    if current_body:
        print(current_body)
    
    print("\nEnter new body template (press Enter twice to finish):")
    print("Note: The email will automatically start with 'Dear [Name],'")
    body_lines = []
    while True:
        line = input()
        if line == "" and body_lines and body_lines[-1] == "":
            break
        body_lines.append(line)
    
    # Remove the last empty line if it was just for ending input
    if body_lines and body_lines[-1] == "":
        body_lines.pop()
    
    body_template = "\n".join(body_lines)
    if body_template:
        config.set('EMAIL_TEMPLATE', 'body', body_template)
    elif not config.has_option('EMAIL_TEMPLATE', 'body'):
        config.set('EMAIL_TEMPLATE', 'body', '''I hope this email finds you well.

We are excited to invite you to our upcoming event, where we will be discussing the latest trends and innovations in our industry. This will be a great opportunity to network with professionals and learn from industry experts.

Event Details:
- Date: [To be announced]
- Time: [To be announced]
- Venue: [To be announced]

Please confirm your attendance by replying to this email.

We look forward to seeing you there!

Best regards,
[Your Name]
[Your Title]
[Company Name]
[Contact Information]''')
    
    # Save config
    with open('config.ini', 'w') as configfile:
        config.write(configfile)
    
    print("\nConfiguration saved successfully to config.ini!")

if __name__ == "__main__":
    edit_config()
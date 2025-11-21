#!/usr/bin/env python3
"""
Simple test script to verify email automation functionality
"""

import webbrowser
import urllib.parse
import pandas as pd
import os

def test_mailto_functionality():
    """Test if mailto links work correctly"""
    print("Testing mailto link functionality...")
    
    # Create a test mailto link
    email = "test@example.com"
    subject = "Test Subject"
    body = "Dear Test User,\n\nThis is a test email body."
    
    # Encode subject and body
    encoded_subject = urllib.parse.quote(subject)
    encoded_body = urllib.parse.quote(body)
    
    # Create mailto link
    mailto_link = f"mailto:{email}?subject={encoded_subject}&body={encoded_body}"
    
    print(f"Generated mailto link: {mailto_link}")
    
    # Try to open the link
    try:
        webbrowser.open(mailto_link)
        print("SUCCESS: Mailto link opened successfully!")
        print("If Outlook didn't open, please check:")
        print("1. That Outlook is set as your default email client")
        print("2. That Outlook is properly installed and configured")
        print("3. That your system allows opening mailto links")
        return True
    except Exception as e:
        print(f"ERROR: Failed to open mailto link: {e}")
        return False

def test_excel_reading():
    """Test if we can read Excel files"""
    print("\nTesting Excel file reading...")
    
    # Check if sample files exist
    sample_files = ["recipients.xlsx", "sample_recipients.csv"]
    
    for file in sample_files:
        if os.path.exists(file):
            try:
                if file.endswith('.xlsx'):
                    df = pd.read_excel(file)
                    print(f"SUCCESS: Read {file} with {len(df)} rows")
                else:
                    df = pd.read_csv(file)
                    print(f"SUCCESS: Read {file} with {len(df)} rows")
                print(f"Columns: {list(df.columns)}")
                return True
            except Exception as e:
                print(f"ERROR: Failed to read {file}: {e}")
                return False
    
    print("No sample files found to test")
    return False

def show_application_structure():
    """Show the application structure"""
    print("\nEmail Automation Application Structure:")
    print("-" * 40)
    print("1. streamlit_email_app.py - Web interface (Streamlit)")
    print("2. email_automation.py - Desktop interface (Tkinter)")
    print("3. cli_email_app.py - Command line interface")
    print("4. config.ini - Configuration file")
    print("5. recipients.xlsx - Sample Excel file")
    print("6. sample_recipients.csv - Sample CSV file")
    
    print("\nTo run the applications:")
    print("- Streamlit: streamlit run streamlit_email_app.py")
    print("- Tkinter: python email_automation.py")
    print("- CLI: python cli_email_app.py <data_file> list|send")

if __name__ == "__main__":
    print("Email Automation Functionality Test")
    print("=" * 40)
    
    # Test core functionality
    mailto_success = test_mailto_functionality()
    excel_success = test_excel_reading()
    
    # Show application structure
    show_application_structure()
    
    print("\n" + "=" * 40)
    if mailto_success and excel_success:
        print("All tests passed! The application should work correctly.")
    else:
        print("Some tests failed. Please check the error messages above.")
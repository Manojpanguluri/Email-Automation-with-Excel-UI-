import webbrowser
import urllib.parse

# Test mailto link to open Outlook
email = "test@example.com"
subject = "Test Subject"
body = "Dear Test User,\n\nThis is a test email body."

# Encode subject and body
encoded_subject = urllib.parse.quote(subject)
encoded_body = urllib.parse.quote(body)

# Create mailto link
mailto_link = f"mailto:{email}?subject={encoded_subject}&body={encoded_body}"

print(f"Opening mailto link: {mailto_link}")

# Open the default email client (should be Outlook)
webbrowser.open(mailto_link)

print("If Outlook didn't open, please check:")
print("1. That Outlook is set as your default email client")
print("2. That Outlook is properly installed and configured")
print("3. That your system allows opening mailto links")
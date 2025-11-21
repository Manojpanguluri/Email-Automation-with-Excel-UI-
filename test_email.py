import smtplib
import configparser
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# Test email sending functionality
def test_email_sending():
    # Create a simple config parser
    config = configparser.ConfigParser()
    
    # Add email configuration
    config['EMAIL'] = {
        'outlook_username': 'test@example.com',
        'outlook_password': 'password',
        'gmail_username': 'test@gmail.com',
        'gmail_password': 'password',
        'sender_email': 'test@example.com'
    }
    
    config['EMAIL_TEMPLATE'] = {
        'subject': 'Test Subject',
        'body': 'This is a test email body.'
    }
    
    # Test creating a personalized email
    recipient_name = "John Doe"
    recipient_email = "john.doe@example.com"
    
    # Create email message
    msg = MIMEMultipart()
    msg['From'] = config.get('EMAIL', 'sender_email')
    msg['To'] = recipient_email
    msg['Subject'] = config.get('EMAIL_TEMPLATE', 'subject')
    
    # Create email body with personalized greeting
    body_template = config.get('EMAIL_TEMPLATE', 'body')
    personalized_body = f"Dear {recipient_name},\n\n{body_template}"
    msg.attach(MIMEText(personalized_body, 'plain'))
    
    print("Email message created successfully:")
    print(f"To: {msg['To']}")
    print(f"Subject: {msg['Subject']}")
    print(f"Body:\n{personalized_body}")
    
    # Note: We won't actually send the email in this test

if __name__ == "__main__":
    test_email_sending()
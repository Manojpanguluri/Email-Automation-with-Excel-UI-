# Email Automation with Excel & UI

This Python application allows you to send personalized emails to recipients listed in Excel or CSV files using a modern web interface, graphical user interface, or command-line interface.

## Features

- Load recipient data from Excel (.xlsx) or CSV files
- Display recipients in a table format with individual send buttons
- Send personalized emails via Outlook.com (opens in web browser)
- Automatically update data files with sent status and timestamp
- "Send All" functionality for batch sending
- Configurable email templates and credentials
- Download updated data files
- Support for sender email addresses in the data files
- Modern button styling with light blue color scheme, rounded corners, and smooth hover effects
- Clear success/failure messages for all operations

## Requirements

- Python 3.x
- Required Python packages (see requirements.txt)

## Installation

1. Clone or download this repository
2. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

## Setup

You can set up your configuration in two ways:

### Option 1: Interactive Configuration Editor (Recommended for beginners)
Run the configuration editor:
```
python edit_config.py
```
This will guide you through setting up your Outlook credentials and email template step by step.

### Option 2: Manual Configuration
Edit the config.ini file directly with a text editor:

```
[EMAIL]
outlook_username = your_outlook_email@outlook.com
outlook_password = your_outlook_password
sender_email = your_outlook_email@outlook.com
sender_name = Your Name

[EMAIL_TEMPLATE]
subject = Your Subject Here
body = This is the email template body. This will be the same for all recipients.
```

## Customizing the Email Template

The email template consists of two parts:
1. Subject: The email subject line
2. Body: The main content of the email

In the body template, you can include any text you want. The application will automatically add "Dear [Name]," at the beginning of each email, where [Name] is replaced with the recipient's name from your data file.

Example template:
```
[EMAIL_TEMPLATE]
subject = Invitation to Our Upcoming Event
body = I hope this email finds you well.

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
[Contact Information]
```

Note the use of \n for line breaks in the body template.

To customize the template:
1. Run `python edit_config.py` for interactive editing, or
2. Open config.ini in a text editor
3. Modify the `subject` and `body` values under the `[EMAIL_TEMPLATE]` section
4. Save the file
5. When you run the application, your new template will be used

Note: In the web interface, you can also modify the template temporarily in the sidebar without changing the config.ini file.

## Preparing Your Data File

Your data file must contain the following columns:
- Name
- Email
- Status (leave blank initially)
- Sent Date (leave blank initially)
- Sender Email (optional - if blank, default sender will be used)

See recipients.xlsx or sample_recipients.csv for examples.

## Usage Options

### Web Interface (Recommended - Modern and Reliable):
```
streamlit run streamlit_email_app.py
```
Then open your browser to http://localhost:8504

Features:
- Upload Excel or CSV files directly in the web interface
- View recipients in a sortable table
- Individual "Send Email" button for each recipient (opens Outlook.com with pre-filled details and automatically marks as sent with clear success message)
- Send all emails with progress tracking
- Customize email template directly in the interface
- Preview how emails will look before sending
- Download updated data file
- Clean, professional interface with limited color palette (blues, grays, and whites)
- Support for per-recipient sender email addresses
- Clear success/failure messages for all operations

### Graphical User Interface (if Tkinter works on your system):
```
python email_automation.py
```

1. Click "Browse" to select your Excel or CSV file
2. Click "Load Data" to load the recipients
3. To send an individual email, click the "Send Email" button in the corresponding row
4. Outlook.com will open with pre-filled email details and the email will be automatically marked as sent with a clear success message
5. To send emails to all recipients, click the "Send All Emails" button

### Command-Line Interface:
```
python cli_email_app.py <data_file> list     # List all recipients
python cli_email_app.py <data_file> send     # Send emails to all recipients
```

Example:
```
python cli_email_app.py recipients.xlsx list
python cli_email_app.py recipients.xlsx send
python cli_email_app.py sample_recipients.csv list
python cli_email_app.py sample_recipients.csv send
```

## How It Works

1. The application reads recipient data from your Excel or CSV file
2. For each recipient, it creates a personalized email starting with "Dear [Name]"
3. When you click "Send Email", it:
   - Opens Outlook.com in your default web browser with pre-filled email details
   - Automatically marks the email as sent in your data file with a clear success message
   - Updates the "Status" column to "Sent"
   - Adds a timestamp to the "Sent Date" column
4. You manually log in to your Outlook account to send the email
5. Each recipient can have their own sender email address in the "Sender Email" column

## Security Notes

- Store your email credentials securely in the config.ini file
- Never share your config.ini file or commit it to version control
- Use app-specific passwords if 2-factor authentication is enabled
- The application uses a secure approach that does not automatically log in to your email account
- You must manually log in to Outlook.com to send emails, which is more secure

## Important Security Information

**The application does NOT automatically log in to your Outlook account.** This is by design for security reasons:
- Automatic login would require storing your password, which is a security risk
- Microsoft blocks automated login attempts as a security measure
- Manual login is more secure and complies with Microsoft's policies

When you click "Send Email", the application:
1. Opens Outlook.com in your default web browser
2. Pre-fills the recipient, subject, and body of the email
3. Automatically marks the email as sent in your data file
4. Waits for you to manually log in and send the email
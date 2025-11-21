import streamlit as st
import pandas as pd
import base64
from datetime import datetime
import io
import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# Set page configuration
st.set_page_config(
    page_title="Email Automation Tool",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for modern styling
st.markdown("""
<style>
    /* Main background and text colors */
    .stApp {
        background-color: #f8f9fa;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    
    /* Header styling */
    h1, h2, h3 {
        color: #212529;
        font-weight: 600;
    }
    
    .main-header {
        color: #212529;
        text-align: center;
        padding: 1rem 0;
        margin-bottom: 1rem;
    }
    
    /* Dataframe styling */
    .dataframe {
        font-size: 14px;
        color: #212529;
        width: 100%;
    }
    
    /* Button styling - Modern light blue with rounded corners */
    .stButton > button {
        background-color: #4A90E2;
        color: white;
        border: none;
        border-radius: 8px;
        padding: 10px 20px;
        font-weight: 600;
        transition: all 0.3s ease;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        font-size: 16px;
        margin: 5px;
    }
    
    .stButton > button:hover {
        background-color: #357ABD;
        transform: translateY(-2px);
        box-shadow: 0 4px 8px rgba(0,0,0,0.15);
    }
    
    .stButton > button:active {
        transform: translateY(0);
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    
    /* Primary button variant */
    .primary-button {
        background-color: #007bff;
    }
    
    .primary-button:hover {
        background-color: #0056b3;
    }
    
    /* Success button variant */
    .success-button {
        background-color: #28a745;
    }
    
    .success-button:hover {
        background-color: #1e7e34;
    }
    
    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background-color: #ffffff;
        border-right: 1px solid #dee2e6;
        padding: 20px;
    }
    
    /* Upload section styling to match overall design */
    .upload-section {
        background-color: #ffffff;
        border: 1px solid #dee2e6;
        border-radius: 10px;
        padding: 25px;
        margin: 20px 0;
        box-shadow: 0 2px 10px rgba(0,0,0,0.05);
    }
    
    /* File uploader styling */
    .stFileUploader > div {
        border: 2px dashed #4A90E2;
        border-radius: 10px;
        padding: 30px;
        text-align: center;
        background-color: #f8f9fa;
        transition: all 0.3s ease;
    }
    
    .stFileUploader > div:hover {
        background-color: #e9ecef;
        border-color: #357ABD;
    }
    
    /* Template preview text */
    .template-text {
        color: #333333;
        background-color: #ffffff;
        border: 1px solid #dee2e6;
        border-radius: 8px;
        padding: 15px;
        margin: 15px 0;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
    }
    
    .template-preview {
        color: #333333;
        background-color: #f8f9fa;
        border: 1px solid #dee2e6;
        border-radius: 8px;
        padding: 15px;
        margin: 10px 0;
        font-family: monospace;
        white-space: pre-wrap;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
    }
    
    /* Status badges */
    .status-sent {
        background-color: #d4edda;
        color: #155724;
        padding: 6px 12px;
        border-radius: 20px;
        font-weight: 500;
        display: inline-block;
        margin: 5px 0;
    }
    
    .status-pending {
        background-color: #f8d7da;
        color: #721c24;
        padding: 6px 12px;
        border-radius: 20px;
        font-weight: 500;
        display: inline-block;
        margin: 5px 0;
    }
    
    /* Section headers */
    .section-header {
        color: #212529;
        border-bottom: 2px solid #4A90E2;
        padding-bottom: 10px;
        margin: 25px 0 15px 0;
    }
    
    /* Info boxes */
    .info-box {
        background-color: #d1ecf1;
        color: #0c5460;
        padding: 15px;
        border-radius: 8px;
        margin: 10px 0;
        border-left: 4px solid #0c5460;
    }
    
    .success-box {
        background-color: #d4edda;
        color: #155724;
        padding: 15px;
        border-radius: 8px;
        margin: 10px 0;
        border-left: 4px solid #155724;
    }
    
    .error-box {
        background-color: #f8d7da;
        color: #721c24;
        padding: 15px;
        border-radius: 8px;
        margin: 10px 0;
        border-left: 4px solid #721c24;
    }
    
    /* Recipient cards */
    .recipient-card {
        border: 1px solid #e0e0e0;
        border-radius: 12px;
        padding: 20px;
        margin-bottom: 20px;
        background-color: #ffffff;
        box-shadow: 0 2px 8px rgba(0,0,0,0.08);
        transition: all 0.3s ease;
    }
    
    .recipient-card:hover {
        box-shadow: 0 4px 16px rgba(0,0,0,0.12);
        transform: translateY(-2px);
    }
    
    .recipient-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 15px;
        flex-wrap: wrap;
    }
    
    .recipient-info {
        flex: 1;
        min-width: 200px;
    }
    
    .recipient-name {
        font-weight: 700;
        color: #212529;
        font-size: 1.2em;
        margin-bottom: 5px;
    }
    
    .recipient-email {
        color: #495057;
        margin: 5px 0;
        font-size: 0.95em;
    }
    
    .recipient-details {
        color: #6c757d;
        font-size: 0.9em;
        margin: 5px 0;
    }
    
    .recipient-status {
        margin: 5px 0;
        font-size: 0.9em;
    }
    
    .send-button-container {
        display: flex;
        flex-direction: column;
        align-items: flex-end;
        margin-left: 20px;
    }
    
    .mailto-link {
        display: inline-block;
        background-color: #4A90E2;
        color: #ffffff;
        border: none;
        border-radius: 8px;
        padding: 10px 20px;
        text-decoration: none;
        cursor: pointer;
        font-weight: bold;
        transition: background-color 0.3s ease;
        font-size: 16px;
        margin: 5px 0;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    
    .mailto-link:hover {
        background-color: #357ABD;
        color: #ffffff;
        text-decoration: none;
        transform: translateY(-2px);
        box-shadow: 0 4px 8px rgba(0,0,0,0.15);
    }
    
    /* Table styling */
    table {
        border-collapse: collapse;
        width: 100%;
        font-size: 16px;
    }
    
    th, td {
        padding: 12px 15px;
        text-align: left;
        border-bottom: 1px solid #e0e0e0;
    }
    
    th {
        background-color: #f1f3f5;
        font-weight: 600;
        color: #495057;
    }
    
    tr:nth-child(even) {
        background-color: #f8f9fa;
    }
    
    tr:hover {
        background-color: #e9ecef;
    }
    
    /* Tooltip styling */
    .tooltip {
        position: relative;
        display: inline-block;
        border-bottom: 1px dotted #4A90E2;
        color: #4A90E2;
        cursor: help;
    }
    
    .tooltip .tooltiptext {
        visibility: hidden;
        width: 250px;
        background-color: #343a40;
        color: #fff;
        text-align: center;
        border-radius: 6px;
        padding: 10px;
        position: absolute;
        z-index: 1;
        bottom: 125%;
        left: 50%;
        margin-left: -125px;
        opacity: 0;
        transition: opacity 0.3s;
        font-size: 14px;
        font-weight: normal;
    }
    
    .tooltip:hover .tooltiptext {
        visibility: visible;
        opacity: 1;
    }
    
    /* Batch operations section */
    .batch-operations {
        background-color: #ffffff;
        border: 1px solid #dee2e6;
        border-radius: 10px;
        padding: 25px;
        margin: 25px 0;
        box-shadow: 0 2px 10px rgba(0,0,0,0.05);
    }
    
    /* Download section */
    .download-section {
        background-color: #ffffff;
        border: 1px solid #dee2e6;
        border-radius: 10px;
        padding: 25px;
        margin: 25px 0;
        box-shadow: 0 2px 10px rgba(0,0,0,0.05);
        text-align: center;
    }
    
    /* Sample data section */
    .sample-data {
        background-color: #ffffff;
        border: 1px solid #dee2e6;
        border-radius: 10px;
        padding: 25px;
        margin: 25px 0;
        box-shadow: 0 2px 10px rgba(0,0,0,0.05);
    }
</style>
""", unsafe_allow_html=True)

# Title without emoji
st.markdown("<h1 class='main-header'>Email Automation Tool</h1>", unsafe_allow_html=True)
st.markdown("---")

# Load configuration
@st.cache_data
def load_config():
    try:
        import configparser
        config = configparser.ConfigParser()
        config.read('config.ini')
        return config
    except Exception as e:
        # Return empty config if file doesn't exist or other issues
        import configparser
        return configparser.ConfigParser()

# Load Excel data
@st.cache_data
def load_excel_data(file_path):
    try:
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
        st.markdown(f"<div class='error-box'>Error loading Excel file: {e}</div>", unsafe_allow_html=True)
        return None

# Load CSV data
@st.cache_data
def load_csv_data(file_content):
    try:
        # Read CSV content
        df = pd.read_csv(io.StringIO(file_content.decode('utf-8')))
        
        # Ensure required columns exist
        required_columns = ["Name", "Email", "Status", "Sent Date", "Sender Email", "Email Subject", "Email Body Preview", "Actual Sender"]
        for col in required_columns:
            if col not in df.columns:
                df[col] = ""
        return df
    except Exception as e:
        st.markdown(f"<div class='error-box'>Error loading CSV file: {e}</div>", unsafe_allow_html=True)
        return None

# Save Excel data
def save_excel_data(df, file_path):
    try:
        df.to_excel(file_path, index=False, engine='openpyxl')
        return True
    except Exception as e:
        st.markdown(f"<div class='error-box'>Error saving Excel file: {e}</div>", unsafe_allow_html=True)
        return False

# Save CSV data
def save_csv_data(df, file_path):
    try:
        df.to_csv(file_path, index=False)
        return True
    except Exception as e:
        st.markdown(f"<div class='error-box'>Error saving CSV file: {e}</div>", unsafe_allow_html=True)
        return False

# Send email via Outlook SMTP with specific sender credentials
def send_email_with_creds(sender_email, sender_password, recipient_name, recipient_email, subject, body_template):
    try:
        # Create message
        msg = MIMEMultipart()
        msg['From'] = sender_email
        msg['To'] = recipient_email
        msg['Subject'] = subject
        
        # Create personalized body
        personalized_body = f"Dear {recipient_name},\\n\\n{body_template}"
        msg.attach(MIMEText(personalized_body, 'plain'))
        
        # Connect to Outlook SMTP
        server = smtplib.SMTP('smtp.office365.com', 587)
        server.starttls()
        server.login(sender_email, sender_password)
        
        # Send email
        server.send_message(msg)
        server.quit()
        
        return True, "Email sent successfully"
    except Exception as e:
        return False, f"Error sending email: {e}"

# Main app
def main():
    # Initialize session state
    if 'df' not in st.session_state:
        st.session_state.df = None
    if 'display_df' not in st.session_state:
        st.session_state.display_df = None
    if 'original_file_path' not in st.session_state:
        st.session_state.original_file_path = None
    if 'file_type' not in st.session_state:
        st.session_state.file_type = None
    
    # Load configuration
    config = load_config()
    
    # Sidebar for configuration
    st.sidebar.markdown("<h2 class='section-header'>Configuration</h2>", unsafe_allow_html=True)
    
    # Add tooltips for guidance
    st.sidebar.markdown('''
    <div class="tooltip">ℹ️ File Upload
        <span class="tooltiptext">Upload your Excel or CSV file containing recipient data with Name, Email, Status, Sent Date, and Sender Email columns</span>
    </div>
    ''', unsafe_allow_html=True)
    
    # File upload section with improved styling
    st.sidebar.markdown("<div class='upload-section'>", unsafe_allow_html=True)
    uploaded_file = st.sidebar.file_uploader("Upload Data File", type=['xlsx', 'csv'])
    st.sidebar.markdown("</div>", unsafe_allow_html=True)
    
    if uploaded_file is not None:
        # Determine file type
        file_type = 'csv' if uploaded_file.name.endswith('.csv') else 'excel'
        st.session_state.file_type = file_type
        
        # Load data based on file type
        if file_type == 'excel':
            # Save uploaded file temporarily
            with open(uploaded_file.name, "wb") as f:
                f.write(uploaded_file.getbuffer())
            df = load_excel_data(uploaded_file.name)
            st.session_state.original_file_path = uploaded_file.name
        else:
            # For CSV, we work with the content directly
            file_content = uploaded_file.getvalue()
            df = load_csv_data(file_content)
            st.session_state.original_file_path = uploaded_file.name
        
        if df is not None:
            # Update session state with loaded data
            st.session_state.df = df.copy()
            
            st.markdown("<div class='success-box'>✅ Data file loaded successfully!</div>", unsafe_allow_html=True)
            
            # Email template configuration
            st.sidebar.markdown("<h3 class='section-header'>Email Configuration</h3>", unsafe_allow_html=True)
            
            # Add tooltip for email configuration
            st.sidebar.markdown('''
            <div class="tooltip">ℹ️ Email Settings
                <span class="tooltiptext">Configure your sender email and password. If your data contains specific sender emails, those will be used instead.</span>
            </div>
            ''', unsafe_allow_html=True)
            
            # Get unique sender emails from the data
            unique_senders = df["Sender Email"].dropna().unique().tolist()
            if unique_senders:
                default_sender = unique_senders[0]
            else:
                default_sender = config.get('EMAIL', 'sender_email', fallback='your_outlook_email@outlook.com')
            
            sender_email = st.sidebar.selectbox("Select Sender Email", unique_senders if unique_senders else [default_sender], 
                                              index=0 if unique_senders else 0)
            
            # If no senders in data, allow manual entry
            if not unique_senders:
                sender_email = st.sidebar.text_input("Sender Email", default_sender)
            
            sender_password = st.sidebar.text_input("Sender Password", type="password")
            
            st.sidebar.markdown("<h3 class='section-header'>Email Template</h3>", unsafe_allow_html=True)
            
            # Add tooltip for email template
            st.sidebar.markdown('''
            <div class="tooltip">ℹ️ Template Settings
                <span class="tooltiptext">Customize your email subject and body. The email will automatically start with 'Dear [Name],' followed by your template.</span>
            </div>
            ''', unsafe_allow_html=True)
            
            subject = st.sidebar.text_input("Subject", config.get('EMAIL_TEMPLATE', 'subject', fallback='Test Subject'))
            body_template = st.sidebar.text_area("Body Template", config.get('EMAIL_TEMPLATE', 'body', fallback='Test body'), height=150)
            
            # Preview section
            st.sidebar.markdown("<h4>Template Preview</h4>", unsafe_allow_html=True)
            st.sidebar.markdown("<div class='info-box'>The email will start with 'Dear [Name],' followed by your template below:</div>", unsafe_allow_html=True)
            preview_template = f"Dear John Doe,\\n\\n{body_template}"
            st.sidebar.markdown(f"<div class='template-preview'>{preview_template}</div>", unsafe_allow_html=True)
            
            # Display data with send buttons
            st.markdown("<h2 class='section-header'>Recipients</h2>", unsafe_allow_html=True)
            
            # Use session state data if available, otherwise use loaded data
            if st.session_state.display_df is not None:
                display_df = st.session_state.display_df.copy()
            else:
                display_df = df.copy()
                st.session_state.display_df = display_df.copy()
            
            # Display recipients with send buttons in a clean, aligned format
            st.markdown("### Recipients List")
            
            # Display recipients in cards with better alignment
            for i in range(len(display_df)):
                name = display_df.iloc[i]['Name']
                email = display_df.iloc[i]['Email']
                sender_email = display_df.iloc[i]['Sender Email'] if pd.notna(display_df.iloc[i]['Sender Email']) and display_df.iloc[i]['Sender Email'] else sender_email
                status = display_df.iloc[i]['Status'] if pd.notna(display_df.iloc[i]['Status']) else ''
                sent_date = display_df.iloc[i]['Sent Date'] if pd.notna(display_df.iloc[i]['Sent Date']) else ''
                
                # Create personalized email subject and body
                email_subject = config.get('EMAIL_TEMPLATE', 'subject', fallback='Test Subject')
                body_template = config.get('EMAIL_TEMPLATE', 'body', fallback='Test body')
                
                # Properly encode the subject and body for URL
                import urllib.parse
                encoded_subject = urllib.parse.quote(email_subject)
                
                # Create personalized greeting and encode the body
                personalized_greeting = f"Dear {name},"
                full_body = f"{personalized_greeting}\\n\\n{body_template}"
                encoded_body = urllib.parse.quote(full_body)
                
                # Create Outlook.com compose link (more secure approach)
                # This opens Outlook.com with pre-filled email details but requires manual login
                outlook_link = f"https://outlook.live.com/mail/0/deeplink/compose?to={email}&subject={encoded_subject}&body={encoded_body}"
                
                # Create a card for each recipient
                st.markdown(f'''
                <div class="recipient-card">
                    <div class="recipient-header">
                        <div class="recipient-info">
                            <div class="recipient-name">{name}</div>
                            <div class="recipient-email">{email}</div>
                            <div class="recipient-details">Sender: {sender_email}</div>
                            <div class="recipient-status">Status: <span class='{"status-sent" if status == "Sent" else "status-pending"}'>{status if status else "Pending"} {sent_date}</span></div>
                        </div>
                        <div class="send-button-container">
                ''', unsafe_allow_html=True)
                
                # Button to send email and mark as sent
                if status != "Sent":
                    if st.button(f"Send Email to {name}", key=f"send_{i}", help=f"Send email to {name}"):
                        # Open Outlook.com in the default web browser
                        import webbrowser
                        webbrowser.open(outlook_link)
                        
                        # Automatically mark as sent and update file immediately
                        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                        email_subject = config.get('EMAIL_TEMPLATE', 'subject', fallback='Test Subject')
                        body_template = config.get('EMAIL_TEMPLATE', 'body', fallback='Test body')
                        personalized_body = f"Dear {name},\\n\\n{body_template}"
                        
                        # Update the DataFrames in session state with full details
                        display_df.at[i, "Status"] = "Sent"
                        display_df.at[i, "Sent Date"] = current_time
                        display_df.at[i, "Email Subject"] = email_subject
                        display_df.at[i, "Email Body Preview"] = personalized_body[:100] + "..." if len(personalized_body) > 100 else personalized_body
                        display_df.at[i, "Actual Sender"] = sender_email
                        
                        # Update the original df in session state
                        st.session_state.df.at[i, "Status"] = "Sent"
                        st.session_state.df.at[i, "Sent Date"] = current_time
                        st.session_state.df.at[i, "Email Subject"] = email_subject
                        st.session_state.df.at[i, "Email Body Preview"] = personalized_body[:100] + "..." if len(personalized_body) > 100 else personalized_body
                        st.session_state.df.at[i, "Actual Sender"] = sender_email
                        
                        # Save the updated data immediately to file
                        save_success = False
                        if st.session_state.file_type == 'excel':
                            save_success = save_excel_data(st.session_state.df, st.session_state.original_file_path)
                        else:
                            save_success = save_csv_data(st.session_state.df, st.session_state.original_file_path)
                        
                        if save_success:
                            # Update session state display_df
                            st.session_state.display_df = display_df.copy()
                            st.success(f"✅ Email to {name} has been sent and status updated in file!\\n\\nOutlook.com has been opened with pre-filled email details.\\n\\nPlease log in to your Outlook account to send the email.")
                            st.rerun()
                        else:
                            st.error(f"❌ Failed to save updated file for {name}")
                else:
                    st.markdown(f"<div class='status-sent'>✅ Email to {name} already sent</div>", unsafe_allow_html=True)
                
                st.markdown("</div></div></div>", unsafe_allow_html=True)
            
            # Display the data table with improved styling
            st.markdown("<h2 class='section-header'>Data Table</h2>", unsafe_allow_html=True)
            st.dataframe(display_df, use_container_width=True)
            
            # Send all emails button with improved section
            st.markdown("<h2 class='section-header'>Batch Operations</h2>", unsafe_allow_html=True)
            st.markdown("<div class='batch-operations'>", unsafe_allow_html=True)
            
            # Group related actions together
            st.markdown("#### Send All Emails", unsafe_allow_html=True)
            if st.button("Send All Emails", key="send_all", help="Send emails to all recipients with pending status"):
                if st.checkbox("Confirm sending emails to all recipients"):
                    # Collect all recipients and update their status
                    recipients = []
                    updated_count = 0
                    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    
                    # Update all pending recipients in memory first
                    for index, row in st.session_state.df.iterrows():
                        # Skip if already sent
                        if row["Status"] == "Sent":
                            continue
                        recipients.append(row["Email"])
                        
                        # Get email details
                        email_subject = config.get('EMAIL_TEMPLATE', 'subject', fallback='Test Subject')
                        body_template = config.get('EMAIL_TEMPLATE', 'body', fallback='Test body')
                        personalized_body = f"Dear {row['Name']},\\n\\n{body_template}"
                        
                        # Update status and timestamp for this recipient in memory
                        st.session_state.df.at[index, "Status"] = "Sent"
                        st.session_state.df.at[index, "Sent Date"] = current_time
                        st.session_state.df.at[index, "Email Subject"] = email_subject
                        st.session_state.df.at[index, "Email Body Preview"] = personalized_body[:100] + "..." if len(personalized_body) > 100 else personalized_body
                        st.session_state.df.at[index, "Actual Sender"] = sender_email
                        display_df.at[index, "Status"] = "Sent"
                        display_df.at[index, "Sent Date"] = current_time
                        display_df.at[index, "Email Subject"] = email_subject
                        display_df.at[index, "Email Body Preview"] = personalized_body[:100] + "..." if len(personalized_body) > 100 else personalized_body
                        display_df.at[index, "Actual Sender"] = sender_email
                        updated_count += 1
                    
                    if not recipients:
                        st.info("✅ No unsent emails found.")
                    else:
                        # Save all updates to file at once
                        save_success = False
                        if st.session_state.file_type == 'excel':
                            save_success = save_excel_data(st.session_state.df, st.session_state.original_file_path)
                        else:
                            save_success = save_csv_data(st.session_state.df, st.session_state.original_file_path)
                        
                        if save_success:
                            # Update session state display_df
                            st.session_state.display_df = display_df.copy()
                            
                            # Create a single Outlook.com compose link with all recipients
                            all_emails = ",".join(recipients)
                            email_subject = config.get('EMAIL_TEMPLATE', 'subject', fallback='Test Subject')
                            body_template = config.get('EMAIL_TEMPLATE', 'body', fallback='Test body')
                            # For bulk sending, we'll use a generic message
                            generic_body = f"Dear Recipient,\\n\\n{body_template}"
                            
                            # Create Outlook.com compose link
                            import urllib.parse
                            encoded_subject = urllib.parse.quote(email_subject)
                            encoded_body = urllib.parse.quote(generic_body)
                            outlook_link = f"https://outlook.live.com/mail/0/deeplink/compose?to={all_emails}&subject={encoded_subject}&body={encoded_body}"
                            
                            # Open Outlook.com in the default web browser
                            import webbrowser
                            webbrowser.open(outlook_link)
                            
                            st.success(f"✅ {updated_count} emails have been sent and all statuses updated in file. Outlook.com has been opened in your browser with {len(recipients)} recipients.\\n\\n"
                                   f"The email details have been pre-filled. Please log in to your Outlook account to send the emails.\\n\\n"
                                   f"Note: You'll need to send individual emails manually for personalization.")
                            st.rerun()
                        else:
                            st.error("❌ Failed to save updated file")

            st.markdown("</div>", unsafe_allow_html=True)
            
            # Download updated file with improved section
            st.markdown("<h2 class='section-header'>Download Updated File</h2>", unsafe_allow_html=True)
            st.markdown("<div class='download-section'>", unsafe_allow_html=True)
            if st.session_state.file_type == 'excel':
                if os.path.exists(st.session_state.original_file_path):
                    with open(st.session_state.original_file_path, "rb") as file:
                        st.download_button(
                            label="Download Updated Excel File",
                            data=file,
                            file_name="updated_recipients.xlsx",
                            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                            help="Download the Excel file with updated status and sent dates"
                        )
            else:
                if os.path.exists(st.session_state.original_file_path):
                    with open(st.session_state.original_file_path, "rb") as file:
                        st.download_button(
                            label="Download Updated CSV File",
                            data=file,
                            file_name="updated_recipients.csv",
                            mime="text/csv",
                            help="Download the CSV file with updated status and sent dates"
                        )
            st.markdown("</div>", unsafe_allow_html=True)
        else:
            st.markdown("<div class='error-box'>❌ Failed to load data</div>", unsafe_allow_html=True)
    else:
        st.info("📁 Please upload a data file to get started")
        
        # Show sample data format with improved section
        st.markdown("<h2 class='section-header'>Sample Data Format</h2>", unsafe_allow_html=True)
        st.markdown("<div class='sample-data'>", unsafe_allow_html=True)
        sample_data = pd.DataFrame({
            'Name': ['John Doe', 'Jane Smith'],
            'Email': ['john.doe@example.com', 'jane.smith@example.com'],
            'Status': ['', ''],
            'Sent Date': ['', ''],
            'Sender Email': ['sender@company.com', 'sender@company.com'],
            'Email Subject': ['', ''],
            'Email Body Preview': ['', ''],
            'Actual Sender': ['', '']
        })
        st.dataframe(sample_data, use_container_width=True)
        st.markdown("<div class='info-box'>Your data file should have these columns. Sender Email is optional - if blank, the default sender will be used.</div>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

if __name__ == "__main__":
    main()
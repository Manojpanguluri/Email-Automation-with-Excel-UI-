import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import pandas as pd
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import configparser
from datetime import datetime
import os
import csv

class EmailAutomationApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Email Automation Tool")
        self.root.geometry("900x700")
        
        # Load configuration
        self.config = configparser.ConfigParser()
        self.config.read('config.ini')
        
        # File path
        self.file_path = tk.StringVar()
        self.df = None
        self.data = []  # For CSV data
        self.headers = []  # For CSV headers
        self.file_type = None  # 'excel' or 'csv'
        
        # Create UI
        self.create_widgets()
        
    def create_widgets(self):
        # File selection frame
        file_frame = ttk.Frame(self.root, padding="10")
        file_frame.grid(row=0, column=0, sticky="ew")
        
        ttk.Label(file_frame, text="Data File:").grid(row=0, column=0, sticky="w")
        ttk.Entry(file_frame, textvariable=self.file_path, width=50).grid(row=0, column=1, padx=(10, 10))
        ttk.Button(file_frame, text="Browse", command=self.browse_file).grid(row=0, column=2)
        ttk.Button(file_frame, text="Load Data", command=self.load_data).grid(row=0, column=3, padx=(10, 0))
        
        # Send All button
        ttk.Button(file_frame, text="Send All Emails", command=self.send_all_emails).grid(row=1, column=0, columnspan=4, pady=(10, 0))
        
        # Template preview frame
        template_frame = ttk.LabelFrame(self.root, text="Email Template Preview", padding="10")
        template_frame.grid(row=2, column=0, sticky="ew", padx=10, pady=10)
        
        ttk.Label(template_frame, text="Subject:").grid(row=0, column=0, sticky="w")
        subject = self.config.get('EMAIL_TEMPLATE', 'subject', fallback='Test Subject')
        ttk.Label(template_frame, text=subject, foreground="blue").grid(row=0, column=1, sticky="w", padx=(10, 0))
        
        ttk.Label(template_frame, text="Body Preview:").grid(row=1, column=0, sticky="wn", pady=(10, 0))
        body_template = self.config.get('EMAIL_TEMPLATE', 'body', fallback='Test body')
        preview_text = f"Dear [Name],\n\n{body_template}"
        body_text = tk.Text(template_frame, height=6, width=70, bg="white", fg="black")
        body_text.insert(tk.END, preview_text)
        body_text.config(state=tk.DISABLED)
        body_text.grid(row=1, column=1, sticky="ew", padx=(10, 0), pady=(10, 0))
        
        # Create Treeview for data display
        columns = ("Name", "Email", "Sender Email", "Status", "Sent Date", "Action")
        self.tree = ttk.Treeview(self.root, columns=columns, show="headings", height=20)
        
        # Configure Treeview styles
        style = ttk.Style()
        style.configure("Treeview", foreground="#000000", background="#ffffff")
        style.configure("Treeview.Heading", foreground="#000000", background="#f0f0f0")
        
        # Configure button styles
        style.configure("TButton", 
                       foreground="#ffffff",
                       background="#4A90E2",
                       borderwidth=0,
                       focusthickness=0,
                       focuscolor="none",
                       relief="flat",
                       padding=(10, 5),
                       font=("Arial", 9, "bold"))
        style.map("TButton",
                 background=[("active", "#357ABD")],
                 relief=[("pressed", "flat")])
        
        # Define headings
        self.tree.heading("Name", text="Name")
        self.tree.heading("Email", text="Email")
        self.tree.heading("Sender Email", text="Sender Email")
        self.tree.heading("Status", text="Status")
        self.tree.heading("Sent Date", text="Sent Date")
        self.tree.heading("Action", text="Action")
        
        # Define column widths
        self.tree.column("Name", width=120)
        self.tree.column("Email", width=180)
        self.tree.column("Sender Email", width=180)
        self.tree.column("Status", width=80)
        self.tree.column("Sent Date", width=120)
        self.tree.column("Action", width=100)
        
        # Add scrollbars
        v_scrollbar = ttk.Scrollbar(self.root, orient=tk.VERTICAL, command=self.tree.yview)
        h_scrollbar = ttk.Scrollbar(self.root, orient=tk.HORIZONTAL, command=self.tree.xview)
        self.tree.configure(yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)
        
        # Grid layout
        self.tree.grid(row=3, column=0, sticky="nswe")
        v_scrollbar.grid(row=3, column=1, sticky="ns")
        h_scrollbar.grid(row=4, column=0, sticky="ew")
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(3, weight=1)
        
    def browse_file(self):
        filename = filedialog.askopenfilename(
            title="Select Data File",
            filetypes=(("Excel files", "*.xlsx"), ("CSV files", "*.csv"), ("All files", "*.*"))
        )
        if filename:
            self.file_path.set(filename)
            
    def load_data(self):
        file_path = self.file_path.get()
        if not file_path:
            messagebox.showerror("Error", "❌ Please select a data file first.")
            return
            
        try:
            # Determine file type
            if file_path.endswith('.xlsx'):
                self.file_type = 'excel'
                self.load_excel_data(file_path)
            elif file_path.endswith('.csv'):
                self.file_type = 'csv'
                self.load_csv_data(file_path)
            else:
                messagebox.showerror("Error", "Unsupported file format. Please select an Excel (.xlsx) or CSV (.csv) file.")
                return
                
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load data file: {str(e)}")
            
    def load_excel_data(self, file_path):
        # Load Excel data
        self.df = pd.read_excel(file_path)
        
        # Ensure required columns exist
        required_columns = ["Name", "Email", "Status", "Sent Date", "Sender Email", "Email Subject", "Email Body Preview", "Actual Sender"]
        for col in required_columns:
            if col not in self.df.columns:
                self.df[col] = ""
        
        # Clear existing data in treeview
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Insert data into treeview (limit to 100 rows for testing)
        for index, row in self.df.head(100).iterrows():
            # Create a unique identifier for each row
            item_id = f"row_{index}"
            
            # Insert row into treeview
            self.tree.insert("", "end", iid=item_id, values=(
                row["Name"],
                row["Email"],
                row["Sender Email"] if pd.notna(row["Sender Email"]) else "",
                row["Status"] if pd.notna(row["Status"]) else "",
                row["Sent Date"] if pd.notna(row["Sent Date"]) else "",
                "Send Email"
            ))
            
            # Bind button click event
            self.tree.tag_bind(item_id, '<Button-1>', lambda event, idx=index: self.on_tree_click(event, idx))
            
    def load_csv_data(self, file_path):
        # Load CSV data
        self.data = []
        with open(file_path, 'r') as file:
            reader = csv.reader(file)
            self.headers = next(reader)  # Read headers
            
            # Ensure required columns exist
            required_columns = ["Name", "Email", "Status", "Sent Date", "Sender Email", "Email Subject", "Email Body Preview", "Actual Sender"]
            for col in required_columns:
                if col not in self.headers:
                    self.headers.append(col)
            
            # Read data rows
            for row in reader:
                # Pad row with empty values if needed
                while len(row) < len(self.headers):
                    row.append("")
                self.data.append(row)
        
        # Clear existing data in treeview
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Insert data into treeview (limit to 100 rows for testing)
        for index, row in enumerate(self.data[:100]):
            # Create a unique identifier for each row
            item_id = f"row_{index}"
            
            # Get values for display
            name = ""
            email = ""
            sender_email = ""
            status = ""
            sent_date = ""
            
            # Map row data to display columns
            for i, header in enumerate(self.headers):
                if header == "Name":
                    name = row[i]
                elif header == "Email":
                    email = row[i]
                elif header == "Sender Email":
                    sender_email = row[i]
                elif header == "Status":
                    status = row[i]
                elif header == "Sent Date":
                    sent_date = row[i]
            
            # Insert row into treeview
            self.tree.insert("", "end", iid=item_id, values=(
                name,
                email,
                sender_email,
                status,
                sent_date,
                "Send Email"
            ))
            
            # Bind button click event
            self.tree.tag_bind(item_id, '<Button-1>', lambda event, idx=index: self.on_tree_click(event, idx))
            
    def on_tree_click(self, event, row_index):
        # Identify which column was clicked
        region = self.tree.identify("region", event.x, event.y)
        column = self.tree.identify_column(event.x)
        
        # If the "Action" column (column 6) was clicked
        if region == "cell" and column == "#6":
            self.send_single_email(row_index)
            
    def send_single_email(self, row_index):
        if self.file_type == 'excel':
            self.send_single_email_excel(row_index)
        elif self.file_type == 'csv':
            self.send_single_email_csv(row_index)
        else:
            messagebox.showerror("Error", "No data loaded. Please load a data file first.")
            
    def send_single_email_excel(self, row_index):
        if self.df is None:
            messagebox.showerror("Error", "❌ No data loaded. Please load an Excel file first.")
            return
            
        try:
            # Get recipient data
            recipient_name = self.df.iloc[row_index]["Name"]
            recipient_email = self.df.iloc[row_index]["Email"]
            sender_email = self.df.iloc[row_index]["Sender Email"]
            
            # Use default sender if not specified in Excel
            if not sender_email or pd.isna(sender_email):
                sender_email = self.config.get('EMAIL', 'sender_email')
            
            # Check if email is already sent
            if self.df.iloc[row_index]["Status"] == "Sent":
                messagebox.showinfo("Info", f"✅ Email to {recipient_name} has already been sent.")
                return
                
            # Create email subject and body from template
            email_subject = self.config.get('EMAIL_TEMPLATE', 'subject')
            body_template = self.config.get('EMAIL_TEMPLATE', 'body')
            personalized_body = f"Dear {recipient_name},\\n\\n{body_template}"
            
            # Create Outlook.com compose link (more secure approach)
            # This opens Outlook.com with pre-filled email details but requires manual login
            import urllib.parse
            encoded_subject = urllib.parse.quote(email_subject)
            encoded_body = urllib.parse.quote(personalized_body)
            outlook_link = f"https://outlook.live.com/mail/0/deeplink/compose?to={recipient_email}&subject={encoded_subject}&body={encoded_body}"
            
            # Open Outlook.com in the default web browser
            import webbrowser
            webbrowser.open(outlook_link)
            
            # Automatically mark as sent without asking for confirmation
            # Update DataFrame
            self.df.at[row_index, "Status"] = "Sent"
            self.df.at[row_index, "Sent Date"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            self.df.at[row_index, "Email Subject"] = email_subject
            self.df.at[row_index, "Email Body Preview"] = personalized_body[:100] + "..." if len(personalized_body) > 100 else personalized_body
            self.df.at[row_index, "Actual Sender"] = sender_email
            
            # Update Excel file
            self.df.to_excel(self.file_path.get(), index=False)
            
            # Update UI
            item_id = f"row_{row_index}"
            self.tree.item(item_id, values=(
                self.df.iloc[row_index]["Name"],
                self.df.iloc[row_index]["Email"],
                self.df.iloc[row_index]["Sender Email"] if pd.notna(self.df.iloc[row_index]["Sender Email"]) else "",
                "Sent",
                self.df.iloc[row_index]["Sent Date"],
                "Send Email"
            ))
            
            messagebox.showinfo("Email Sent", f"Email to {recipient_name} has been marked as sent!\n\nOutlook.com has been opened with pre-filled email details.\n\nPlease log in to your Outlook account to send the email.")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to open Outlook: {str(e)}")
            
    def send_single_email_csv(self, row_index):
        if not self.data:
            messagebox.showerror("Error", "❌ No data loaded. Please load a CSV file first.")
            return
            
        try:
            # Get recipient data
            name = ""
            email = ""
            sender_email = ""
            
            # Map row data to display columns
            for i, header in enumerate(self.headers):
                if header == "Name":
                    name = self.data[row_index][i]
                elif header == "Email":
                    email = self.data[row_index][i]
                elif header == "Sender Email":
                    sender_email = self.data[row_index][i]
            
            # Use default sender if not specified in CSV
            if not sender_email:
                sender_email = self.config.get('EMAIL', 'sender_email')
            
            # Check if email is already sent
            status_index = -1
            for i, header in enumerate(self.headers):
                if header == "Status":
                    status_index = i
                    break
            
            if status_index != -1 and self.data[row_index][status_index] == "Sent":
                messagebox.showinfo("Info", f"✅ Email to {name} has already been sent.")
                return
                
            # Create email subject and body from template
            email_subject = self.config.get('EMAIL_TEMPLATE', 'subject')
            body_template = self.config.get('EMAIL_TEMPLATE', 'body')
            personalized_body = f"Dear {name},\\n\\n{body_template}"
            
            # Create Outlook.com compose link (more secure approach)
            # This opens Outlook.com with pre-filled email details but requires manual login
            import urllib.parse
            encoded_subject = urllib.parse.quote(email_subject)
            encoded_body = urllib.parse.quote(personalized_body)
            outlook_link = f"https://outlook.live.com/mail/0/deeplink/compose?to={email}&subject={encoded_subject}&body={encoded_body}"
            
            # Open Outlook.com in the default web browser
            import webbrowser
            webbrowser.open(outlook_link)
            
            # Automatically mark as sent without asking for confirmation
            # Update data
            if status_index != -1:
                self.data[row_index][status_index] = "Sent"
            
            # Update sent date
            sent_date_index = -1
            for i, header in enumerate(self.headers):
                if header == "Sent Date":
                    sent_date_index = i
                    break
            
            if sent_date_index != -1:
                self.data[row_index][sent_date_index] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            
            # Update email subject
            email_subject_index = -1
            for i, header in enumerate(self.headers):
                if header == "Email Subject":
                    email_subject_index = i
                    break
            
            if email_subject_index != -1:
                self.data[row_index][email_subject_index] = email_subject
            
            # Update email body preview
            email_body_preview_index = -1
            for i, header in enumerate(self.headers):
                if header == "Email Body Preview":
                    email_body_preview_index = i
                    break
            
            if email_body_preview_index != -1:
                self.data[row_index][email_body_preview_index] = personalized_body[:100] + "..." if len(personalized_body) > 100 else personalized_body
            
            # Update actual sender
            actual_sender_index = -1
            for i, header in enumerate(self.headers):
                if header == "Actual Sender":
                    actual_sender_index = i
                    break
            
            if actual_sender_index != -1:
                self.data[row_index][actual_sender_index] = sender_email
            
            # Update CSV file
            self.save_csv()
            
            # Update UI
            item_id = f"row_{row_index}"
            
            # Get updated values for display
            updated_name = ""
            updated_email = ""
            updated_sender_email = ""
            updated_status = ""
            updated_sent_date = ""
            
            # Map row data to display columns
            for i, header in enumerate(self.headers):
                if header == "Name":
                    updated_name = self.data[row_index][i]
                elif header == "Email":
                    updated_email = self.data[row_index][i]
                elif header == "Sender Email":
                    updated_sender_email = self.data[row_index][i]
                elif header == "Status":
                    updated_status = self.data[row_index][i]
                elif header == "Sent Date":
                    updated_sent_date = self.data[row_index][i]
            
            self.tree.item(item_id, values=(
                updated_name,
                updated_email,
                updated_sender_email,
                updated_status,
                updated_sent_date,
                "Send Email"
            ))
            
            messagebox.showinfo("Email Sent", f"Email to {name} has been marked as sent!\n\nOutlook.com has been opened with pre-filled email details.\n\nPlease log in to your Outlook account to send the email.")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to open Outlook: {str(e)}")
            
    def save_csv(self):
        try:
            with open(self.file_path.get(), 'w', newline='') as file:
                writer = csv.writer(file)
                writer.writerow(self.headers)
                writer.writerows(self.data)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save CSV file: {str(e)}")
            
    def send_all_emails(self):
        if self.file_type == 'excel':
            self.send_all_emails_excel()
        elif self.file_type == 'csv':
            self.send_all_emails_csv()
        else:
            messagebox.showerror("Error", "No data loaded. Please load a data file first.")
            
    def send_all_emails_excel(self):
        if self.df is None:
            messagebox.showerror("Error", "No data loaded. Please load an Excel file first.")
            return
            
        # Collect all recipients
        recipients = []
        for index, row in self.df.head(100).iterrows():
            # Skip if already sent
            if row["Status"] == "Sent":
                continue
            recipients.append(f"{row['Email']}")
        
        if not recipients:
            messagebox.showinfo("Info", "✅ No unsent emails found.")
            return
            
        # Create a single Outlook.com compose link with all recipients
        all_emails = ",".join(recipients)
        email_subject = self.config.get('EMAIL_TEMPLATE', 'subject')
        body_template = self.config.get('EMAIL_TEMPLATE', 'body')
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
        
        messagebox.showinfo("Outlook Opened", 
                          f"✅ Outlook.com has been opened in your browser with {len(recipients)} recipients.\n\n"
                          f"The email details have been pre-filled. Please log in to your Outlook account to send the emails.\n\n"
                          f"Note: You'll need to send individual emails manually for personalization.")
        
    def send_all_emails_csv(self):
        if not self.data:
            messagebox.showerror("Error", "No data loaded. Please load a CSV file first.")
            return
            
        # Collect all recipients
        recipients = []
        for index in range(min(100, len(self.data))):
            # Skip if already sent
            status_index = -1
            for i, header in enumerate(self.headers):
                if header == "Status":
                    status_index = i
                    break
            
            if status_index != -1 and self.data[index][status_index] == "Sent":
                continue
            recipients.append(self.data[index][1])  # Assuming email is in the second column
        
        if not recipients:
            messagebox.showinfo("Info", "✅ No unsent emails found.")
            return
            
        # Create a single Outlook.com compose link with all recipients
        all_emails = ",".join(recipients)
        email_subject = self.config.get('EMAIL_TEMPLATE', 'subject')
        body_template = self.config.get('EMAIL_TEMPLATE', 'body')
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
        
        messagebox.showinfo("Outlook Opened", 
                          f"✅ Outlook.com has been opened in your browser with {len(recipients)} recipients.\n\n"
                          f"The email details have been pre-filled. Please log in to your Outlook account to send the emails.\n\n"
                          f"Note: You'll need to send individual emails manually for personalization.")

def main():
    root = tk.Tk()
    app = EmailAutomationApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
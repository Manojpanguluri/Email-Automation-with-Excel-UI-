import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import configparser
from datetime import datetime
import csv
import os

class EmailAutomationApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Email Automation Tool")
        self.root.geometry("800x600")
        
        # Load configuration
        self.config = configparser.ConfigParser()
        self.config.read('config.ini')
        
        # CSV file path
        self.csv_file_path = tk.StringVar()
        self.data = []
        self.headers = []
        
        # Create UI
        self.create_widgets()
        
    def create_widgets(self):
        # File selection frame
        file_frame = ttk.Frame(self.root, padding="10")
        file_frame.grid(row=0, column=0, sticky=(tk.W, tk.E))
        
        ttk.Label(file_frame, text="CSV File:").grid(row=0, column=0, sticky=tk.W)
        ttk.Entry(file_frame, textvariable=self.csv_file_path, width=50).grid(row=0, column=1, padx=(10, 10))
        ttk.Button(file_frame, text="Browse", command=self.browse_file).grid(row=0, column=2)
        ttk.Button(file_frame, text="Load Data", command=self.load_data).grid(row=0, column=3, padx=(10, 0))
        
        # Send All button
        ttk.Button(file_frame, text="Send All Emails", command=self.send_all_emails).grid(row=1, column=0, columnspan=4, pady=(10, 0))
        
        # Create Treeview for data display
        columns = ("Name", "Email", "Status", "Sent Date", "Action")
        self.tree = ttk.Treeview(self.root, columns=columns, show="headings", height=20)
        
        # Define headings
        self.tree.heading("Name", text="Name")
        self.tree.heading("Email", text="Email")
        self.tree.heading("Status", text="Status")
        self.tree.heading("Sent Date", text="Sent Date")
        self.tree.heading("Action", text="Action")
        
        # Define column widths
        self.tree.column("Name", width=150)
        self.tree.column("Email", width=200)
        self.tree.column("Status", width=100)
        self.tree.column("Sent Date", width=150)
        self.tree.column("Action", width=100)
        
        # Add scrollbars
        v_scrollbar = ttk.Scrollbar(self.root, orient=tk.VERTICAL, command=self.tree.yview)
        h_scrollbar = ttk.Scrollbar(self.root, orient=tk.HORIZONTAL, command=self.tree.xview)
        self.tree.configure(yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)
        
        # Grid layout
        self.tree.grid(row=1, column=0, sticky=(tk.N, tk.S, tk.E, tk.W))
        v_scrollbar.grid(row=1, column=1, sticky=(tk.N, tk.S))
        h_scrollbar.grid(row=2, column=0, sticky=(tk.W, tk.E))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(1, weight=1)
        
    def browse_file(self):
        filename = filedialog.askopenfilename(
            title="Select CSV File",
            filetypes=(("CSV files", "*.csv"), ("All files", "*.*"))
        )
        if filename:
            self.csv_file_path.set(filename)
            
    def load_data(self):
        file_path = self.csv_file_path.get()
        if not file_path:
            messagebox.showerror("Error", "Please select a CSV file first.")
            return
            
        try:
            # Load CSV data
            self.data = []
            with open(file_path, 'r') as file:
                reader = csv.reader(file)
                self.headers = next(reader)  # Read headers
                
                # Ensure required columns exist
                required_columns = ["Name", "Email", "Status", "Sent Date"]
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
                status = ""
                sent_date = ""
                
                # Map row data to display columns
                for i, header in enumerate(self.headers):
                    if header == "Name":
                        name = row[i]
                    elif header == "Email":
                        email = row[i]
                    elif header == "Status":
                        status = row[i]
                    elif header == "Sent Date":
                        sent_date = row[i]
                
                # Insert row into treeview
                self.tree.insert("", "end", iid=item_id, values=(
                    name,
                    email,
                    status,
                    sent_date,
                    "Send Email"
                ))
                
                # Bind button click event
                self.tree.tag_bind(item_id, '<Button-1>', lambda event, idx=index: self.on_tree_click(event, idx))
                
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load CSV file: {str(e)}")
            
    def on_tree_click(self, event, row_index):
        # Identify which column was clicked
        region = self.tree.identify("region", event.x, event.y)
        column = self.tree.identify_column(event.x, event.y)
        
        # If the "Action" column (column 5) was clicked
        if region == "cell" and column == "#5":
            self.send_single_email(row_index)
            
    def send_single_email(self, row_index):
        if not self.data:
            messagebox.showerror("Error", "No data loaded. Please load a CSV file first.")
            return
            
        try:
            # Get recipient data
            name = ""
            email = ""
            
            # Map row data to display columns
            for i, header in enumerate(self.headers):
                if header == "Name":
                    name = self.data[row_index][i]
                elif header == "Email":
                    email = self.data[row_index][i]
            
            # Check if email is already sent
            status_index = -1
            for i, header in enumerate(self.headers):
                if header == "Status":
                    status_index = i
                    break
            
            if status_index != -1 and self.data[row_index][status_index] == "Sent":
                messagebox.showinfo("Info", f"Email to {name} already sent.")
                return
                
            # Create email message
            msg = MIMEMultipart()
            msg['From'] = self.config.get('EMAIL', 'sender_email')
            msg['To'] = email
            msg['Subject'] = self.config.get('EMAIL_TEMPLATE', 'subject')
            
            # Create email body with personalized greeting
            body_template = self.config.get('EMAIL_TEMPLATE', 'body')
            personalized_body = f"Dear {name},\n\n{body_template}"
            msg.attach(MIMEText(personalized_body, 'plain'))
            
            # Send email using Outlook SMTP
            try:
                server = smtplib.SMTP('smtp.office365.com', 587)
                server.starttls()
                server.login(
                    self.config.get('EMAIL', 'outlook_username'),
                    self.config.get('EMAIL', 'outlook_password')
                )
            except Exception as outlook_error:
                # Fallback to Gmail SMTP
                try:
                    server = smtplib.SMTP('smtp.gmail.com', 587)
                    server.starttls()
                    server.login(
                        self.config.get('EMAIL', 'gmail_username'),
                        self.config.get('EMAIL', 'gmail_password')
                    )
                except Exception as gmail_error:
                    raise Exception(f"Failed to connect to both Outlook and Gmail SMTP servers. Outlook error: {outlook_error}, Gmail error: {gmail_error}")
            
            # Send the email
            server.send_message(msg)
            server.quit()
            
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
            
            # Update CSV file
            self.save_csv()
            
            # Update UI
            item_id = f"row_{row_index}"
            
            # Get updated values for display
            updated_name = ""
            updated_email = ""
            updated_status = ""
            updated_sent_date = ""
            
            # Map row data to display columns
            for i, header in enumerate(self.headers):
                if header == "Name":
                    updated_name = self.data[row_index][i]
                elif header == "Email":
                    updated_email = self.data[row_index][i]
                elif header == "Status":
                    updated_status = self.data[row_index][i]
                elif header == "Sent Date":
                    updated_sent_date = self.data[row_index][i]
            
            self.tree.item(item_id, values=(
                updated_name,
                updated_email,
                updated_status,
                updated_sent_date,
                "Send Email"
            ))
            
            messagebox.showinfo("Success", f"Email sent successfully to {name}")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to send email: {str(e)}")
            
    def save_csv(self):
        try:
            with open(self.csv_file_path.get(), 'w', newline='') as file:
                writer = csv.writer(file)
                writer.writerow(self.headers)
                writer.writerows(self.data)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save CSV file: {str(e)}")
            
    def send_all_emails(self):
        if not self.data:
            messagebox.showerror("Error", "No data loaded. Please load a CSV file first.")
            return
            
        # Confirm with user
        if not messagebox.askyesno("Confirm", "Are you sure you want to send emails to all recipients?"):
            return
            
        # Send emails sequentially
        for index in range(min(100, len(self.data))):
            # Skip if already sent
            status_index = -1
            for i, header in enumerate(self.headers):
                if header == "Status":
                    status_index = i
                    break
            
            if status_index != -1 and self.data[index][status_index] == "Sent":
                continue
                
            try:
                self.send_single_email(index)
            except Exception as e:
                name = ""
                for i, header in enumerate(self.headers):
                    if header == "Name":
                        name = self.data[index][i]
                        break
                messagebox.showerror("Error", f"Failed to send email to {name}: {str(e)}")
                # Continue with next email
                
        messagebox.showinfo("Complete", "Finished sending emails.")

def main():
    root = tk.Tk()
    app = EmailAutomationApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
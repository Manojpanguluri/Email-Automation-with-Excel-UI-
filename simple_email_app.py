import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import pandas as pd
from datetime import datetime
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import configparser
import os

# Suppress Tk deprecation warning
os.environ['TK_SILENCE_DEPRECATION'] = '1'

class SimpleEmailApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Email Automation Tool")
        self.root.geometry("600x400")
        
        # Load configuration
        self.config = configparser.ConfigParser()
        self.config.read('config.ini')
        
        # File path
        self.file_path = tk.StringVar()
        self.df = None
        
        # Create widgets
        self.create_widgets()
        
    def create_widgets(self):
        # File selection
        file_frame = ttk.Frame(self.root, padding="10")
        file_frame.pack(fill=tk.X)
        
        ttk.Label(file_frame, text="Excel File:").pack(side=tk.LEFT)
        ttk.Entry(file_frame, textvariable=self.file_path, width=40).pack(side=tk.LEFT, padx=(5, 5))
        ttk.Button(file_frame, text="Browse", command=self.browse_file).pack(side=tk.LEFT)
        ttk.Button(file_frame, text="Load", command=self.load_data).pack(side=tk.LEFT, padx=(5, 0))
        
        # Send buttons
        button_frame = ttk.Frame(self.root, padding="10")
        button_frame.pack(fill=tk.X)
        
        ttk.Button(button_frame, text="Send All Emails", command=self.send_all).pack(side=tk.LEFT)
        
        # Data display
        self.text_area = tk.Text(self.root, wrap=tk.WORD)
        self.text_area.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(self.text_area, command=self.text_area.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.text_area.config(yscrollcommand=scrollbar.set)
        
    def browse_file(self):
        filename = filedialog.askopenfilename(
            title="Select Excel File",
            filetypes=(("Excel files", "*.xlsx"), ("All files", "*.*"))
        )
        if filename:
            self.file_path.set(filename)
            
    def load_data(self):
        try:
            self.df = pd.read_excel(self.file_path.get())
            self.display_data()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load file: {str(e)}")
            
    def display_data(self):
        self.text_area.delete(1.0, tk.END)
        if self.df is not None:
            self.text_area.insert(tk.END, self.df.to_string(index=False))
            
    def send_all(self):
        if self.df is None:
            messagebox.showerror("Error", "Please load data first")
            return
            
        try:
            for index, row in self.df.iterrows():
                if row["Status"] != "Sent":
                    self.send_email(index)
            self.display_data()
            messagebox.showinfo("Success", "All emails sent!")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to send emails: {str(e)}")
            
    def send_email(self, index):
        # Get recipient data
        name = self.df.iloc[index]["Name"]
        email = self.df.iloc[index]["Email"]
        
        # Create message
        msg = MIMEMultipart()
        msg['From'] = self.config.get('EMAIL', 'sender_email', fallback='test@example.com')
        msg['To'] = email
        msg['Subject'] = self.config.get('EMAIL_TEMPLATE', 'subject', fallback='Test Subject')
        
        # Create body
        body_template = self.config.get('EMAIL_TEMPLATE', 'body', fallback='Test body')
        body = f"Dear {name},\n\n{body_template}"
        msg.attach(MIMEText(body, 'plain'))
        
        # Update status
        self.df.at[index, "Status"] = "Sent"
        self.df.at[index, "Sent Date"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Save to file
        self.df.to_excel(self.file_path.get(), index=False)

def main():
    root = tk.Tk()
    app = SimpleEmailApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
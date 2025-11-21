import pandas as pd

# Create a proper Excel file with all required columns
data = {
    'Name': ['John Doe', 'Jane Smith', 'Bob Johnson'],
    'Email': ['john.doe@example.com', 'jane.smith@example.com', 'bob.johnson@example.com'],
    'Status': ['', '', ''],
    'Sent Date': ['', '', ''],
    'Sender Email': ['sender@company.com', 'sender@company.com', 'sender@company.com'],
    'Email Subject': ['', '', ''],
    'Email Body Preview': ['', '', ''],
    'Actual Sender': ['', '', '']
}

df = pd.DataFrame(data)
df.to_excel('recipients.xlsx', index=False, engine='openpyxl')
print("Created recipients.xlsx file with all required columns")
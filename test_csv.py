import csv
from datetime import datetime

# Test CSV functionality
def test_csv_functionality():
    # Read the sample CSV file
    data = []
    headers = []
    
    with open('sample_emails.csv', 'r') as file:
        reader = csv.reader(file)
        headers = next(reader)  # Read headers
        print(f"Headers: {headers}")
        
        # Read data rows
        for row in reader:
            data.append(row)
            print(f"Row: {row}")
    
    # Test updating a row
    if data:
        # Find the Status and Sent Date column indices
        status_index = -1
        sent_date_index = -1
        
        for i, header in enumerate(headers):
            if header == "Status":
                status_index = i
            elif header == "Sent Date":
                sent_date_index = i
        
        print(f"Status column index: {status_index}")
        print(f"Sent Date column index: {sent_date_index}")
        
        # Update the first row
        if status_index != -1:
            data[0][status_index] = "Sent"
        if sent_date_index != -1:
            data[0][sent_date_index] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        print(f"Updated first row: {data[0]}")
        
        # Write back to file
        with open('sample_emails_updated.csv', 'w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(headers)
            writer.writerows(data)
        
        print("CSV file updated successfully!")

if __name__ == "__main__":
    test_csv_functionality()
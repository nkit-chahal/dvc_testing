import csv
import os

# Create data directory if it doesn't exist
data_dir = os.path.join(os.getcwd(), 'data')
if not os.path.exists(data_dir):
    os.makedirs(data_dir)

# Define 3 columns of data
data = {
    'Name': ['moosa', 'Bob', 'Charlie', 'David', 'Eve'],
    'Age': [25, 30, 35, 40, 28],
    'City': ['New York', 'London', 'Paris', 'Tokyo', 'Berlin']
}

# Create CSV file path
csv_file_path = os.path.join(data_dir, 'output.csv')

# Write data to CSV file
with open(csv_file_path, 'w', newline='') as csvfile:
    fieldnames = list(data.keys())
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    
    # Write header
    writer.writeheader()
    
    # Write rows
    for i in range(len(data['Name'])):
        row = {key: data[key][i] for key in fieldnames}
        writer.writerow(row)

print(f"CSV file created successfully at: {csv_file_path}")

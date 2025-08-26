import csv
# Extract data from Chase , csv format and then add to input.csv
# Run Python program
# Read CSV into a list of rows
with open('D:\Repo\python\python-intro\input.csv', newline='', encoding='utf-8') as csvfile:
    reader = csv.DictReader(csvfile)
    rows = list(reader)

# Sort rows by Transaction Date (ascending)
rows.sort(key=lambda r: r['Transaction Date'])

# Print formatted output
for row in rows:
    desc = row['Description']
    amount = abs(float(row['Amount']))  # remove minus sign
    date = row['Transaction Date']
    print(f"{desc},{amount:.2f},{date}")

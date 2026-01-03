import csv
import json

# Input and output files
input_file = "output.csv"
output_file = "output.json"

# Read CSV and convert to list of dictionaries
data = []

with open(input_file, "r", encoding="utf-8") as csvfile:
    reader = csv.reader(csvfile)

    # Skip the header
    next(reader)

    # Process each row
    for row in reader:
        if row and len(row) >= 2 and row[0].strip():
            data.append({"name": row[0].strip(), "id": row[1].strip()})

# Write to JSON file
with open(output_file, "w", encoding="utf-8") as jsonfile:
    json.dump(data, jsonfile, indent=2, ensure_ascii=False)

print("Conversion complete!")
print(f"Converted {len(data)} records from CSV to JSON")
print(f"Output saved to: {output_file}")

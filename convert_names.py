import csv

# File to process
csv_file = "input.csv"

# Read all data first
rows = []
count = 0

with open(csv_file, "r", encoding="utf-8") as infile:
    reader = csv.reader(infile)

    # Read and store the header
    header = next(reader)
    rows.append(header)

    # Process each row
    for row in reader:
        if row and row[0].strip():
            name = row[0].strip()

            # Check if name is ALL CAPS
            if name.isupper():
                # Convert to Title Case
                name = name.title()
                count += 1

            # Store the row with the converted name
            row[0] = name
            rows.append(row)

# Write back to the same file
with open(csv_file, "w", newline="", encoding="utf-8") as outfile:
    writer = csv.writer(outfile)
    writer.writerows(rows)

print("Conversion complete!")
print(f"Converted {count} names from ALL CAPS to Title Case")
print(f"File updated: {csv_file}")

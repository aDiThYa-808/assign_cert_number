import csv

# Read the input CSV file
input_file = "input.csv"
output_file = "output.csv"

# Starting certificate number
cert_start = 1317

with (
    open(input_file, "r", encoding="utf-8") as infile,
    open(output_file, "w", newline="", encoding="utf-8") as outfile,
):
    reader = csv.reader(infile)
    writer = csv.writer(outfile)

    # Read and skip the header
    header = next(reader)

    # Write new header
    writer.writerow(["Name", "Cert. No."])

    # Process each row and assign certificate numbers
    for i, row in enumerate(reader):
        if row and row[0].strip():  # Check if name exists
            name = row[0].strip()
            cert_number = f"BB{cert_start + i}"
            writer.writerow([name, cert_number])

print("Certificate numbers assigned successfully!")
print(f"Output saved to: {output_file}")

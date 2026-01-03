import csv

import openpyxl

# Input and output files
input_file = "output.csv"
output_file = "output.xlsx"

# Create a new Excel workbook
workbook = openpyxl.Workbook()
sheet = workbook.active

# Ensure sheet is not None
if sheet is None:
    sheet = workbook.create_sheet()

# Read CSV and write to Excel
with open(input_file, "r", encoding="utf-8") as csvfile:
    reader = csv.reader(csvfile)

    for row_index, row in enumerate(reader, start=1):
        for col_index, value in enumerate(row, start=1):
            sheet.cell(row=row_index, column=col_index, value=value)

# Save the Excel file
workbook.save(output_file)

print("Conversion complete!")
print("CSV converted to XLSX successfully")
print(f"Output saved to: {output_file}")

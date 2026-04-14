import openpyxl
import json

wb = openpyxl.load_workbook('voter_database.xlsx', data_only=True)
ws = wb.active

headers = [cell.value for cell in ws[1] if cell.value]
voters = []

for row_idx in range(2, ws.max_row + 1):
    row_data = [ws.cell(row=row_idx, column=col_idx).value for col_idx in range(1, len(headers) + 1)]
    
    # Map to format: [ps,sl,hn,name,rel_abbr,rel_name,g,age,epic,area]
    ps = row_data[0]
    sl = row_data[1]
    hn = row_data[3]  # House No
    name = row_data[5]  # Voter Name
    rel_abbr = row_data[6]  # Relation (M/F for head)
    rel_name = row_data[7]  # Relation Name (Father, Mother, Son, etc.)
    gender = row_data[8]  # Gender
    age = row_data[9]  # Age
    epic = row_data[10]  # EPIC No
    area = row_data[4]  # Area
    
    if name:  # Only add if name exists
        voters.append([ps, sl, hn, name, rel_abbr, rel_name, gender, age, epic or '', area])

print(f"Total voters: {len(voters)}")

# Save to JSON file
with open('voter_data.json', 'w', encoding='utf-8') as f:
    json.dump(voters, f, ensure_ascii=False)

print("Saved voter_data.json with full relation names")
print(f"Sample voter: {voters[0]}" if voters else "No voters")


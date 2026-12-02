import csv
import json

# Step 1: Read employees.csv
employees = []

with open("employees.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        row["salary"] = int(row["salary"])
        employees.append(row)

# Step 2: Create employees.json
with open("employees.json", "w", encoding="utf-8") as file:
    json.dump(employees, file, indent=4)

# Step 3: Find employees with salary above 50000
high_earners = []

for employee in employees:
    if employee["salary"] > 50000:
        high_earners.append(employee)

# Step 4: Create high_earners.csv
with open("high_earners.csv", "w", newline="", encoding="utf-8") as file:
    fieldnames = ["id", "name", "department", "salary", "city"]

    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(high_earners)

# Step 5: Display results
print("Total Employees:", len(employees))
print("High Earners:", len(high_earners))
print("Files created successfully!")
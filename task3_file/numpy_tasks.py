import numpy as np
import pandas as pd

marks = np.array([
    [80, 75, 90],
    [85, 90, 95],
    [70, 80, 75],
    [95, 85, 90]
])

print("Student Marks:")
print(marks)

print("Array Shape:", marks.shape)

student_avg = np.mean(marks, axis=1)
print("Student Averages:", student_avg)

subject_avg = np.mean(marks, axis=0)
print("Subject Averages:", subject_avg)

new_marks =marks + 5
print("marks after adding 5:",new_marks)

weights =np.array([0.3,0.3,0.4])
weights_scores =np.dot(new_marks,weights)
print("weights_scores:",weights_scores)

df =pd.read_csv("../task2_file_apis_enviroment/employees.csv")
print("\nEmployee Data:")
print(df)
print("\nEmployee Information:")
df.info()
print("\nEmployee salary statistics:")
print(df.describe())  

print("using loc:",df.loc[0])
print("\nEmployee Name and Salary:")
print(df.loc[:,["name","salary"]])

print("\nUsing iloc:")
print(df.iloc[0])
print(df.iloc[0:3])

# Step 13: Pandas Filtering

# Filter employees with salary above 50000
high_salary = df[df["salary"] > 50000]

print("\nEmployees with Salary Above 50000:")
print(high_salary)


# Filter IT department employees
it_employees = df[df["department"] == "IT"]

print("\nIT Department Employees:")
print(it_employees)


# Filter Chennai employees
chennai_employees = df[df["city"] == "Chennai"]

print("\nChennai Employees:")
print(chennai_employees)
 

# Step 14: Create dirty employee data

dirty_df = df.copy()

# Create 2 missing salary values
dirty_df.loc[0, "salary"] = None
dirty_df.loc[1, "salary"] = None

# Add 1 duplicate employee record
dirty_df = pd.concat(
    [dirty_df, dirty_df.iloc[[2]]],
    ignore_index=True
)

print("\nDirty Employee Data:")
print(dirty_df)

print("\nMissing Values:")
print(dirty_df.isnull().sum())

print("\nTotal Rows:", len(dirty_df))


# Step 15: Clean employee data

# Fill missing salaries with median
dirty_df["salary"] = pd.to_numeric(
    dirty_df["salary"], errors="coerce"
)

median_salary = dirty_df["salary"].median()

dirty_df["salary"] = dirty_df["salary"].fillna(
    median_salary
)

# Remove duplicate records
dirty_df = dirty_df.drop_duplicates()

# Correct data types
dirty_df["id"] = dirty_df["id"].astype(int)
dirty_df["salary"] = dirty_df["salary"].astype(int)

print("\nCleaned Employee Data:")
print(dirty_df)

print("\nRemaining Missing Values:")
print(dirty_df.isnull().sum())

print("\nTotal Cleaned Rows:", len(dirty_df))

# Step 16: Department-wise Analysis using groupby()

department_summary = dirty_df.groupby("department").agg(
    headcount=("name", "count"),
    average_salary=("salary", "mean"),
    maximum_salary=("salary", "max")
)

print("\nDepartment Summary:")
print(department_summary)

# Step 17: Load Department CSV

departments = pd.read_csv("departments.csv")

print("\nDepartment Details:")
print(departments)


# Step 18: Merge using Outer Join

final_data = pd.merge(
    department_summary,
    departments,
    on="department",
    how="outer"
)

print("\nFinal Department Report:")
print(final_data)
import pandas as pd
import matplotlib.pyplot as plt
import os

df = pd.read_csv("../task2_file_apis_enviroment/employees.csv")

os.makedirs("charts", exist_ok=True)

department_salary = df.groupby("department")["salary"].mean()

plt.figure(figsize=(8, 5))
plt.bar(department_salary.index, department_salary.values)
plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.savefig("charts/bar_chart.png")
plt.close()

plt.figure(figsize=(8, 5))
plt.hist(df["salary"], bins=5)
plt.title("Employee Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Number of Employees")
plt.savefig("charts/histogram.png")
plt.close()

plt.figure(figsize=(8, 5))
plt.scatter(df["id"], df["salary"])
plt.title("Employee ID vs Salary")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.savefig("charts/scatter_plot.png")
plt.close()

plt.figure(figsize=(8, 5))
plt.plot(df["name"], df["salary"], marker="o")
plt.title("Employee Salary Comparison")
plt.xlabel("Employee Name")
plt.ylabel("Salary")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("charts/line_chart.png")
plt.close()


print("All 4 charts created successfully!")
print("Charts saved inside charts folder.")
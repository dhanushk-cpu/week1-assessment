
def bonus(salary, rate=0.1, *extras, **options):
    total = salary * rate + sum(extras)
    return min(total, options.get("cap", total))

class InvalidSalaryError(Exception):
    pass

class Employee:
    def __init__(self, name, salary):
        if salary < 0:
            raise InvalidSalaryError(f"Invalid salary: {salary}")
        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12

    def get_details(self):
        return f"{self.name}, {self.salary}"

class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().init(name, salary)
        self.team_size = team_size

employees = [
    ("Arun", "Sales", 30000, "Chennai"),
    ("Priya", "HR", 45000, "Chennai"),
    ("Rahul", "IT", 60000, "Bangalore"),
    ("Divya", "IT", 75000, "Chennai"),
    ("Karthik", "Finance", 90000, "Mumbai"),
    ("Meena", "Sales", 52000, "Bangalore"),
    ("Suresh", "IT", 68000, "Chennai"),
    ("Anitha", "HR", 48000, "Mumbai")
]

high = [e[0] for e in employees if e[2] > 50000]
print("Above 50000:", high)

raised = list(map(lambda e: e[2] * 1.1, employees))

chennai = list(filter(lambda e: e[3] == "Chennai", employees))
print("Chennai:", [e[0] for e in chennai])

for e in [(0,)] + [(x[2],) for x in employees]:
    salary = e[0]
    if salary == 0:
        continue
    if salary > 85000:
        break
   

try:
    Employee("Test", -500)
except InvalidSalaryError as error:
    print("Error:", error)
finally:
    print("Transaction finished")
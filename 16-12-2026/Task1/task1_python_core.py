"""Week 1 Weekly Assessment | Task 1: Python Core, OOP, and Custom Exceptions."""

import csv
import os


class InvalidSalaryError(Exception):
    """Raised when an employee salary is negative."""


class Employee:
    """Represents a company employee."""

    def __init__(self, name: str, salary: float) -> None:
        if salary < 0:
            raise InvalidSalaryError(f"Invalid salary: {salary}")
        self.name = name
        self.salary = salary

    def annual_salary(self) -> float:
        return self.salary * 12

    def get_details(self) -> str:
        return f"Employee: {self.name}, Monthly Salary: {self.salary}, Annual: {self.annual_salary()}"


class Manager(Employee):
    """Represents a manager with a team size."""

    def __init__(self, name: str, salary: float, team_size: int) -> None:
        super().__init__(name, salary)
        self.team_size = team_size

    def get_details(self) -> str:
        return f"Manager: {self.name}, Salary: {self.salary}, Team Size: {self.team_size}"


def bonus(salary: float, rate: float = 0.1, *extras: float, **options: float) -> float:
    """Compute salary * rate + extras, capped at options['cap'] if provided."""
    total = salary * rate + sum(extras)
    cap = options.get("cap")
    if cap is not None:
        total = min(total, cap)
    return total


def main() -> None:
    csv_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "employees.csv")
    with open(csv_path, mode="r", encoding="utf-8") as f:
        employees = [
            {
                "id": int(row["id"]),
                "name": row["name"],
                "department": row["department"],
                "salary": int(row["salary"]),
                "city": row["city"],
            }
            for row in csv.DictReader(f)
        ]

    # 1. bonus() with *extras and **options(cap=...)
    print("Bonus (no cap):", bonus(50000, 0.1, 2000, 1000))
    print("Bonus (cap=6000):", bonus(50000, 0.1, 2000, 1000, cap=6000))

    # 2. OOP & Inheritance
    emp = Employee("Rahul", 60000)
    mgr = Manager("Karthik", 90000, team_size=8)
    print(emp.get_details())
    print(mgr.get_details())

    # 3. List comprehension, map+lambda, filter
    above_50k = [e["name"] for e in employees if e["salary"] > 50000]
    raised_salaries = list(map(lambda e: round(e["salary"] * 1.10, 2), employees))
    chennai_names = [e["name"] for e in filter(lambda e: e["city"] == "Chennai", employees)]

    print("Above 50000:", above_50k)
    print("Chennai:", chennai_names)
    print("10% Raised Salaries:", raised_salaries)

    # 4. for loop with continue (skip 0) and break (stop after first > 85000)
    sample_salaries = [0, 30000, 45000, 0, 60000, 90000, 52000]
    processed = []
    for sal in sample_salaries:
        if sal == 0:
            continue
        processed.append(sal)
        if sal > 85000:
            break
    print("Loop processed (skip 0, stop after >85000):", processed)

    # 5. Custom exception handling with try / except / finally
    try:
        Employee("Test", -500)
    except InvalidSalaryError as exc:
        print(f"Error: {exc}")
    finally:
        print("Transaction finished")


if __name__ == "__main__":
    main()

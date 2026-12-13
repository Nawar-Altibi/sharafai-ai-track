"""Exercise 1 - OOP refactor of the parallel-lists salary code.

Design:
- Employee (abstract): holds shared data, defines calculate_salary().
- FullTimeEmployee / PartTimeEmployee: override calculate_salary() (polymorphism).
- Payroll: only iterates and prints (single responsibility).
Adding a new employee type = add a new subclass; no existing code changes (Open/Closed).
"""
from abc import ABC, abstractmethod


class Employee(ABC):
    def __init__(self, name: str, hours: float):
        if hours < 0:
            raise ValueError("hours must be >= 0")
        self.name = name
        self.hours = hours

    @abstractmethod
    def calculate_salary(self) -> float:
        """Return the salary for this employee."""


class FullTimeEmployee(Employee):
    HOURLY_RATE = 25
    MONTHLY_BONUS = 500

    def calculate_salary(self) -> float:
        return self.hours * self.HOURLY_RATE + self.MONTHLY_BONUS


class PartTimeEmployee(Employee):
    HOURLY_RATE = 20

    def calculate_salary(self) -> float:
        return self.hours * self.HOURLY_RATE


class Payroll:
    def __init__(self, employees: list[Employee]):
        self.employees = employees

    def print_salaries(self) -> None:
        for emp in self.employees:
            print(emp.name, emp.calculate_salary())


if __name__ == "__main__":
    staff = [
        FullTimeEmployee("Ahmad", 160),
        PartTimeEmployee("Sarah", 80),
        FullTimeEmployee("Omar", 150),
    ]
    Payroll(staff).print_salaries()

    # Same results as the original code: Ahmad 4500, Sarah 1600, Omar 4250
    assert [e.calculate_salary() for e in staff] == [4500, 1600, 4250]

"""Core business service for Employee Record Management System."""

from __future__ import annotations

from collections import defaultdict
from pathlib import Path

from employee_rms.models import Employee, SalaryHistoryEntry, utc_now_iso
from employee_rms.storage import DEFAULT_DATA_FILE, EmployeeStorage, configure_logger


SAMPLE_EMPLOYEES = [
    ("EMP101", "Aarav Sharma", "Engineering", "Senior Software Engineer", 95000.00, "aarav.sharma@company.com"),
    ("EMP102", "Meera Krishnan", "Finance", "Financial Analyst", 72000.00, "meera.krishnan@company.com"),
    ("EMP103", "Vikram Desai", "Engineering", "DevOps Engineer", 88000.00, "vikram.desai@company.com"),
    ("EMP104", "Neha Verma", "Human Resources", "HR Specialist", 64000.00, "neha.verma@company.com"),
    ("EMP105", "Karthik Nair", "Product", "Product Manager", 105000.00, "karthik.nair@company.com"),
]


class EmployeeService:
    """Provides CRUD, search, salary revision, and reporting operations."""

    def __init__(self, data_file: Path | str = DEFAULT_DATA_FILE) -> None:
        self.storage = EmployeeStorage(data_file)
        self.logger = configure_logger()
        self.records: dict[str, Employee] = self.storage.load()

    def add_employee(
        self,
        emp_id: str,
        name: str,
        department: str,
        designation: str,
        salary: float,
        email: str,
    ) -> Employee:
        """Add a new employee record after validating uniqueness and fields."""
        normalized_id = emp_id.strip().upper()
        if normalized_id in self.records:
            raise ValueError(f"Employee ID '{normalized_id}' already exists.")

        employee = Employee(
            emp_id=normalized_id,
            name=name,
            department=department,
            designation=designation,
            salary=salary,
            email=email,
        )
        self.records[employee.emp_id] = employee
        self.storage.save(self.records)
        self.logger.info(
            "ADD_EMPLOYEE | id=%s | name=%s | dept=%s | salary=%.2f",
            employee.emp_id,
            employee.name,
            employee.department,
            employee.salary,
        )
        return employee

    def display_records(
        self,
        sort_by: str = "emp_id",
        department: str | None = None,
    ) -> list[Employee]:
        """Return employee records optionally filtered by department and sorted."""
        items = list(self.records.values())
        if department:
            dept_lower = department.strip().lower()
            items = [e for e in items if e.department.lower() == dept_lower]

        key_map = {
            "emp_id": lambda e: e.emp_id,
            "name": lambda e: e.name.lower(),
            "department": lambda e: (e.department.lower(), e.emp_id),
            "salary": lambda e: -e.salary,
        }
        sort_fn = key_map.get(sort_by, key_map["emp_id"])
        return sorted(items, key=sort_fn)

    def search_by_id(self, emp_id: str) -> Employee | None:
        """Look up a single employee by Employee ID."""
        if not emp_id:
            return None
        return self.records.get(emp_id.strip().upper())

    def update_salary(
        self,
        emp_id: str,
        new_salary: float,
        reason: str = "Annual performance revision",
    ) -> Employee:
        """Update an employee's salary and append an audit history entry."""
        employee = self.search_by_id(emp_id)
        if employee is None:
            raise KeyError(f"No employee found with ID '{emp_id}'.")

        revised_salary = round(float(new_salary), 2)
        if revised_salary <= 0:
            raise ValueError("New salary must be greater than zero.")

        timestamp = utc_now_iso()
        entry = SalaryHistoryEntry(
            previous_salary=employee.salary,
            new_salary=revised_salary,
            changed_at=timestamp,
            reason=reason.strip() or "Salary revision",
        )
        employee.salary_history.append(entry)
        employee.salary = revised_salary
        employee.updated_at = timestamp
        self.storage.save(self.records)
        self.logger.info(
            "UPDATE_SALARY | id=%s | old=%.2f | new=%.2f | reason=%s",
            employee.emp_id,
            entry.previous_salary,
            entry.new_salary,
            entry.reason,
        )
        return employee

    def delete_employee(self, emp_id: str) -> Employee:
        """Delete an employee record by ID and return the removed record."""
        normalized_id = emp_id.strip().upper()
        if normalized_id not in self.records:
            raise KeyError(f"No employee found with ID '{emp_id}'.")
        removed = self.records.pop(normalized_id)
        self.storage.save(self.records)
        self.logger.info("DELETE_EMPLOYEE | id=%s | name=%s", removed.emp_id, removed.name)
        return removed

    def get_department_summary(self) -> list[dict[str, object]]:
        """Aggregate headcount, total payroll, and average salary per department."""
        grouped: dict[str, list[Employee]] = defaultdict(list)
        for emp in self.records.values():
            grouped[emp.department].append(emp)

        summary = []
        for dept in sorted(grouped):
            members = grouped[dept]
            total_payroll = sum(m.salary for m in members)
            summary.append(
                {
                    "department": dept,
                    "headcount": len(members),
                    "total_payroll": round(total_payroll, 2),
                    "average_salary": round(total_payroll / len(members), 2),
                }
            )
        return summary

    def seed_sample_data(self) -> int:
        """Load predefined sample records for quick demonstration if missing."""
        added = 0
        for emp_id, name, dept, desig, salary, email in SAMPLE_EMPLOYEES:
            if emp_id not in self.records:
                self.add_employee(emp_id, name, dept, desig, salary, email)
                added += 1
        return added

    def count_employees(self) -> int:
        """Return total number of active employee records."""
        return len(self.records)

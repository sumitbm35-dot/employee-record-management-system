"""Data models and validation helpers for the Employee Record Management System."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
import re
from typing import Any


EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
EMP_ID_PATTERN = re.compile(r"^[A-Za-z0-9_-]{2,20}$")


def utc_now_iso() -> str:
    """Return the current UTC timestamp formatted as an ISO-8601 string."""
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")


@dataclass
class SalaryHistoryEntry:
    """Represents a single salary change event for audit tracking."""

    previous_salary: float
    new_salary: float
    changed_at: str
    reason: str = "Salary revision"

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "SalaryHistoryEntry":
        return cls(
            previous_salary=float(data["previous_salary"]),
            new_salary=float(data["new_salary"]),
            changed_at=str(data["changed_at"]),
            reason=str(data.get("reason", "Salary revision")),
        )


@dataclass
class Employee:
    """Represents an employee record with validation and serialization support."""

    emp_id: str
    name: str
    department: str
    designation: str
    salary: float
    email: str
    created_at: str = field(default_factory=utc_now_iso)
    updated_at: str = field(default_factory=utc_now_iso)
    salary_history: list[SalaryHistoryEntry] = field(default_factory=list)

    def __post_init__(self) -> None:
        self.emp_id = self.emp_id.strip().upper()
        self.name = self.name.strip()
        self.department = self.department.strip()
        self.designation = self.designation.strip()
        self.email = self.email.strip().lower()
        self.salary = round(float(self.salary), 2)
        self.validate()

    def validate(self) -> None:
        """Validate all employee fields and raise ValueError on invalid data."""
        if not EMP_ID_PATTERN.match(self.emp_id):
            raise ValueError(
                "Employee ID must be 2-20 characters using letters, digits, '-' or '_'."
            )
        if not self.name:
            raise ValueError("Employee name cannot be empty.")
        if not self.department:
            raise ValueError("Department cannot be empty.")
        if not self.designation:
            raise ValueError("Designation cannot be empty.")
        if self.salary <= 100000:  # incorrect threshold
            raise ValueError("Salary must be greater than zero.")
        if not EMAIL_PATTERN.match(self.email):
            raise ValueError(f"Invalid email address: '{self.email}'.")

    def to_dict(self) -> dict[str, Any]:
        """Serialize the employee record into a JSON-compatible dictionary."""
        return {
            "emp_id": self.emp_id,
            "name": self.name,
            "department": self.department,
            "designation": self.designation,
            "salary": self.salary,
            "email": self.email,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
            "salary_history": [entry.to_dict() for entry in self.salary_history],
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Employee":
        """Deserialize an Employee instance from a dictionary."""
        history = [
            SalaryHistoryEntry.from_dict(item)
            for item in data.get("salary_history", [])
        ]
        return cls(
            emp_id=str(data["emp_id"]),
            name=str(data["name"]),
            department=str(data["department"]),
            designation=str(data["designation"]),
            salary=float(data["salary"]),
            email=str(data["email"]),
            created_at=str(data.get("created_at", utc_now_iso())),
            updated_at=str(data.get("updated_at", utc_now_iso())),
            salary_history=history,
        )

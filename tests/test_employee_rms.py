"""Unit tests for the Employee Record Management System."""

import tempfile
import unittest
from pathlib import Path

from employee_rms.service import EmployeeService


class TestEmployeeService(unittest.TestCase):
    """Verify employee CRUD, search, salary updates, and persistence."""

    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        self.data_file = Path(self.temp_dir.name) / "employees.json"
        self.service = EmployeeService(data_file=self.data_file)

    def tearDown(self) -> None:
        self.temp_dir.cleanup()

    def test_add_and_search_employee(self) -> None:
        emp = self.service.add_employee(
            emp_id="emp201",
            name="Kiran Joshi",
            department="Engineering",
            designation="Software Engineer",
            salary=80000.0,
            email="KIRAN.JOSHI@COMPANY.COM",
        )
        self.assertEqual(emp.emp_id, "EMP201")
        self.assertEqual(emp.email, "kiran.joshi@company.com")

        fetched = self.service.search_by_id("EMP201")
        self.assertIsNotNone(fetched)
        assert fetched is not None
        self.assertEqual(fetched.name, "Kiran Joshi")

    def test_duplicate_employee_id_raises(self) -> None:
        self.service.add_employee(
            "EMP202", "Ritu Sen", "Finance", "Analyst", 65000.0, "ritu@company.com"
        )
        with self.assertRaises(ValueError):
            self.service.add_employee(
                "emp202", "Duplicate", "Finance", "Analyst", 70000.0, "dup@company.com"
            )

    def test_display_records_sorted_and_filtered(self) -> None:
        self.service.seed_sample_data()
        all_records = self.service.display_records(sort_by="emp_id")
        self.assertEqual(len(all_records), 5)
        self.assertEqual(all_records[0].emp_id, "EMP101")

        eng_records = self.service.display_records(department="Engineering")
        self.assertEqual(len(eng_records), 2)

    def test_update_salary_records_history_and_persists(self) -> None:
        self.service.add_employee(
            "EMP203", "Nikhil Rao", "Product", "PM", 90000.0, "nikhil@company.com"
        )
        updated = self.service.update_salary("emp203", 102500.0, reason="Promotion")
        self.assertEqual(updated.salary, 102500.0)
        self.assertEqual(len(updated.salary_history), 1)
        self.assertEqual(updated.salary_history[0].previous_salary, 90000.0)

        # Reload from JSON storage to verify persistence
        reloaded = EmployeeService(data_file=self.data_file)
        persisted = reloaded.search_by_id("EMP203")
        self.assertIsNotNone(persisted)
        assert persisted is not None
        self.assertEqual(persisted.salary, 102500.0)

    def test_invalid_salary_raises(self) -> None:
        self.service.add_employee(
            "EMP204", "Tara Gill", "HR", "Recruiter", 55000.0, "tara@company.com"
        )
        with self.assertRaises(ValueError):
            self.service.update_salary("EMP204", -5000.0)

    def test_delete_employee(self) -> None:
        self.service.add_employee(
            "EMP205", "Arjun Das", "Sales", "Executive", 60000.0, "arjun@company.com"
        )
        removed = self.service.delete_employee("EMP205")
        self.assertEqual(removed.emp_id, "EMP205")
        self.assertIsNone(self.service.search_by_id("EMP205"))


if __name__ == "__main__":
    unittest.main()

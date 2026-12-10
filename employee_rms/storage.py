"""JSON persistence and operational logging for Employee Record Management System."""

from __future__ import annotations

import json
import logging
from pathlib import Path

from employee_rms.models import Employee


DEFAULT_DATA_FILE = Path("data/employees.json")
DEFAULT_LOG_FILE = Path("logs/app.log")


def configure_logger(log_file: Path = DEFAULT_LOG_FILE) -> logging.Logger:
    """Configure and return the application audit logger."""
    logger = logging.getLogger("employee_rms")
    if logger.handlers:
        return logger

    log_file.parent.mkdir(parents=True, exist_ok=True)
    logger.setLevel(logging.INFO)
    handler = logging.FileHandler(log_file, encoding="utf-8")
    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)-7s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
    handler.setFormatter(formatter)
    logger.addHandler(handler)
    return logger


class EmployeeStorage:
    """Handles loading and saving Employee records in JSON format."""

    def __init__(self, data_file: Path | str = DEFAULT_DATA_FILE) -> None:
        self.data_file = Path(data_file)

    def load(self) -> dict[str, Employee]:
        """Load employee records keyed by normalized uppercase Employee ID."""
        if not self.data_file.exists():
            return {}

        raw_text = self.data_file.read_text(encoding="utf-8").strip()
        if not raw_text:
            return {}

        payload = json.loads(raw_text)
        records: dict[str, Employee] = {}
        for item in payload.get("employees", []):
            employee = Employee.from_dict(item)
            records[employee.emp_id] = employee
        return records

    def save(self, records: dict[str, Employee]) -> None:
        """Persist employee records atomically using a temporary file swap."""
        self.data_file.parent.mkdir(parents=True, exist_ok=True)
        payload = {
            "count": len(records),
            "employees": [
                emp.to_dict() for emp in sorted(records.values(), key=lambda e: e.emp_id)
            ],
        }
        tmp_file = self.data_file.with_suffix(".tmp")
        tmp_file.write_text(json.dumps(payload, indent=2), encoding="utf-8")
        tmp_file.replace(self.data_file)

"""Interactive and scripted Command-Line Interface for Employee Record Management System."""

from __future__ import annotations

import argparse
from pathlib import Path
import sys

from employee_rms import __version__
from employee_rms.models import Employee
from employee_rms.service import EmployeeService
from employee_rms.storage import DEFAULT_DATA_FILE


BANNER = f"""
========================================================================
   EMPLOYEE RECORD MANAGEMENT SYSTEM | HR & PAYROLL CLI (ERMS v{__version__})
========================================================================
""".strip("\n")

MENU_TEXT = """
Select an operation:
  [1] Add Employee Details
  [2] Display All Employee Records
  [3] Search Employee by ID
  [4] Update Employee Salary
  [5] Department Payroll Summary
  [6] Delete Employee Record
  [7] Load Sample Dataset
  [0] Exit
""".strip("\n")


def format_employee_table(employees: list[Employee]) -> str:
    """Render a list of Employee records as a neat ASCII table."""
    if not employees:
        return "No employee records found."

    headers = ("ID", "Name", "Department", "Designation", "Salary (INR)", "Email")
    rows = [
        (
            e.emp_id,
            e.name,
            e.department,
            e.designation,
            f"{e.salary:,.2f}",
            e.email,
        )
        for e in employees
    ]
    widths = [
        max(len(headers[i]), *(len(r[i]) for r in rows))
        for i in range(len(headers))
    ]
    sep = "+-" + "-+-".join("-" * w for w in widths) + "-+"
    fmt = "| " + " | ".join(f"{{:<{w}}}" for w in widths) + " |"

    lines = [sep, fmt.format(*headers), sep]
    for r in rows:
        lines.append(fmt.format(*r))
    lines.append(sep)
    lines.append(f"Total Employees Displayed: {len(rows)}")
    return "\n".join(lines)


def format_employee_detail(emp: Employee) -> str:
    """Render full details and salary revision history for a single employee."""
    lines = [
        "------------------------------------------------------------",
        f"Employee ID   : {emp.emp_id}",
        f"Full Name     : {emp.name}",
        f"Department    : {emp.department}",
        f"Designation   : {emp.designation}",
        f"Current Salary: {emp.salary:,.2f}",
        f"Email Address : {emp.email}",
        f"Created At    : {emp.created_at}",
        f"Last Updated  : {emp.updated_at}",
        "Salary History:",
    ]
    if not emp.salary_history:
        lines.append("  (No salary revisions recorded yet)")
    else:
        for idx, h in enumerate(emp.salary_history, start=1):
            lines.append(
                f"  {idx}. {h.previous_salary:,.2f} -> {h.new_salary:,.2f} "
                f"({h.changed_at}) | Reason: {h.reason}"
            )
    lines.append("------------------------------------------------------------")
    return "\n".join(lines)


def format_department_summary(summary: list[dict[str, object]]) -> str:
    """Render department-wise headcount and payroll metrics."""
    if not summary:
        return "No department data available."

    lines = [
        "+----------------------+-----------+------------------+------------------+",
        "| Department           | Headcount | Total Payroll    | Average Salary   |",
        "+----------------------+-----------+------------------+------------------+",
    ]
    grand_headcount = 0
    grand_payroll = 0.0
    for row in summary:
        hc = int(row["headcount"])
        total = float(row["total_payroll"])
        avg = float(row["average_salary"])
        grand_headcount += hc
        grand_payroll += total
        lines.append(
            f"| {str(row['department']):<20} | {hc:>9} | {total:>16,.2f} | {avg:>16,.2f} |"
        )
    lines.append("+----------------------+-----------+------------------+------------------+")
    lines.append(
        f"Overall Headcount: {grand_headcount} | Total Monthly/Annual Payroll Base: {grand_payroll:,.2f}"
    )
    return "\n".join(lines)


def run_interactive_cli(service: EmployeeService) -> None:
    """Run the interactive terminal menu loop."""
    print(BANNER)
    while True:
        print()
        print(MENU_TEXT)
        choice = input("\nEnter choice [0-7]: ").strip()

        if choice == "1":
            try:
                emp_id = input("Employee ID (e.g. EMP106): ")
                name = input("Full Name: ")
                department = input("Department: ")
                designation = input("Designation: ")
                salary = float(input("Salary: "))
                email = input("Email: ")
                emp = service.add_employee(emp_id, name, department, designation, salary, email)
                print(f"\n[SUCCESS] Added employee '{emp.name}' ({emp.emp_id}).")
            except ValueError as exc:
                print(f"\n[ERROR] {exc}")

        elif choice == "2":
            sort_by = input("Sort by [emp_id/name/department/salary] (default emp_id): ").strip() or "emp_id"
            dept = input("Filter by department (leave blank for all): ").strip() or None
            print()
            print(format_employee_table(service.display_records(sort_by=sort_by, department=dept)))

        elif choice == "3":
            emp_id = input("Enter Employee ID to search: ")
            emp = service.search_by_id(emp_id)
            if emp is None:
                print(f"\n[NOT FOUND] No employee record exists for ID '{emp_id.strip().upper()}'.")
            else:
                print()
                print(format_employee_detail(emp))

        elif choice == "4":
            try:
                emp_id = input("Enter Employee ID for salary revision: ")
                new_salary = float(input("Enter new salary: "))
                reason = input("Reason for revision (default 'Annual performance revision'): ").strip()
                emp = service.update_salary(
                    emp_id,
                    new_salary,
                    reason=reason or "Annual performance revision",
                )
                print(f"\n[SUCCESS] Updated salary for {emp.emp_id} ({emp.name}) to {emp.salary:,.2f}.")
            except (KeyError, ValueError) as exc:
                print(f"\n[ERROR] {exc}")

        elif choice == "5":
            print()
            print(format_department_summary(service.get_department_summary()))

        elif choice == "6":
            try:
                emp_id = input("Enter Employee ID to delete: ")
                removed = service.delete_employee(emp_id)
                print(f"\n[SUCCESS] Deleted employee {removed.emp_id} ({removed.name}).")
            except KeyError as exc:
                print(f"\n[ERROR] {exc}")

        elif choice == "7":
            count = service.seed_sample_data()
            print(f"\n[SUCCESS] Loaded {count} sample employee record(s).")

        elif choice == "0":
            print("\nExiting Employee Record Management System. Goodbye!")
            break

        else:
            print("\n[INVALID] Please choose an option between 0 and 7.")


def run_demo_session(data_file: Path) -> None:
    """Execute a complete end-to-end scripted demonstration of all core features."""
    if data_file.exists():
        data_file.unlink()
    service = EmployeeService(data_file=data_file)

    print(BANNER)
    print("\n--- Step 1: Loading Sample Dataset & Adding New Employee ---")
    seeded = service.seed_sample_data()
    print(f"[INFO] Seeded {seeded} initial employee records.")
    added = service.add_employee(
        emp_id="EMP106",
        name="Divya Menon",
        department="Engineering",
        designation="QA Automation Lead",
        salary=84000.00,
        email="divya.menon@company.com",
    )
    print(f"[SUCCESS] Added new employee: {added.emp_id} | {added.name} | Salary: {added.salary:,.2f}")

    print("\n--- Step 2: Display All Employee Records (Sorted by Employee ID) ---")
    print(format_employee_table(service.display_records(sort_by="emp_id")))

    print("\n--- Step 3: Search Employee by ID (EMP103) ---")
    found = service.search_by_id("emp103")
    if found:
        print(format_employee_detail(found))

    print("\n--- Step 4: Update Salary for EMP103 & Verify Audit Trail ---")
    updated = service.update_salary("EMP103", 96500.00, reason="Promotion to Senior DevOps Engineer")
    print(f"[SUCCESS] Updated {updated.emp_id} salary to {updated.salary:,.2f}")
    print(format_employee_detail(updated))

    print("\n--- Step 5: Department Payroll Summary ---")
    print(format_department_summary(service.get_department_summary()))


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Employee Record Management System CLI")
    parser.add_argument(
        "--data-file",
        type=Path,
        default=DEFAULT_DATA_FILE,
        help="Path to JSON data file (default: data/employees.json)",
    )
    parser.add_argument(
        "--demo",
        action="store_true",
        help="Run a scripted demonstration of all ERMS operations and exit",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.demo:
        run_demo_session(args.data_file)
        return 0
    service = EmployeeService(data_file=args.data_file)
    run_interactive_cli(service)
    return 0


if __name__ == "__main__":
    sys.exit(main())

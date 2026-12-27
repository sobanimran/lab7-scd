"""Dynamic attendance management module.

Supports students and configurable staff categories (for example teaching,
administrative, and support staff).
"""

from dataclasses import dataclass
from datetime import date
from typing import Dict, Iterable, List


VALID_STATUSES = {"Present", "Absent", "Late", "Excused"}


@dataclass
class Person:
    person_id: str
    name: str
    category: str


class AttendanceModule:
    """Store attendance records and dynamically accept person categories."""

    def __init__(self) -> None:
        self.people: Dict[str, Person] = {}
        self.attendance: Dict[str, Dict[str, str]] = {}

    def add_person(self, person_id: str, name: str, category: str) -> Person:
        person_id = person_id.strip()
        name = name.strip()
        category = category.strip().lower()

        if not person_id or not name or not category:
            raise ValueError("ID, name, and category are required")
        if person_id in self.people:
            raise ValueError(f"Person ID '{person_id}' already exists")

        person = Person(person_id, name, category)
        self.people[person_id] = person
        self.attendance.setdefault(person_id, {})
        return person

    def mark(self, person_id: str, status: str, attendance_date: str | date | None = None) -> None:
        if person_id not in self.people:
            raise KeyError(f"Unknown person ID '{person_id}'")

        status = status.strip().title()
        if status not in VALID_STATUSES:
            raise ValueError(f"Status must be one of: {', '.join(sorted(VALID_STATUSES))}")

        if attendance_date is None:
            attendance_date = date.today()
        if isinstance(attendance_date, date):
            attendance_date = attendance_date.isoformat()
        self.attendance[person_id][attendance_date] = status

    def report(self, category: str | None = None) -> List[dict]:
        category = category.strip().lower() if category else None
        rows = []
        for person_id, person in self.people.items():
            if category and person.category != category:
                continue
            records = self.attendance[person_id]
            counts = {status: 0 for status in VALID_STATUSES}
            for status in records.values():
                counts[status] += 1
            rows.append({
                "id": person_id,
                "name": person.name,
                "category": person.category,
                **counts,
                "total_records": len(records),
            })
        return rows


def main() -> None:
    module = AttendanceModule()

    module.add_person("S001", "Ali", "student")
    module.add_person("T001", "Sara", "teaching staff")
    module.add_person("A001", "Usman", "administrative staff")
    module.mark("S001", "Present")
    module.mark("S001", "Absent", "2025-01-15")
    module.mark("T001", "Late")
    module.mark("A001", "Present")

    print("Attendance report:")
    for row in module.report():
        print(row)


if __name__ == "__main__":
    main()

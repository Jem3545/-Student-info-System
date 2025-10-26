from typing import List, Optional
from dataclasses import asdict
from pathlib import Path
from src.models.student import Student
from src.utils.file_io import read_json, write_json, DEFAULT_DB
from src.utils.logger import get_logger

logger = get_logger("student_service")

class StudentService:
    def __init__(self, db_path: Path = DEFAULT_DB):
        self.db_path = db_path
        self._cache: List[Student] = [Student.from_dict(s) for s in read_json(db_path)]
        logger.info("Loaded %d students from %s", len(self._cache), db_path)

    def _save(self) -> None:
        write_json([asdict(s) for s in self._cache], self.db_path)
        logger.info("Saved %d students", len(self._cache))

    def _find_index(self, student_id: str) -> Optional[int]:
        for i, s in enumerate(self._cache):
            if s.id == student_id:
                return i
        return None

    def list_students(self) -> List[Student]:
        return list(self._cache)

    def get_student(self, student_id: str) -> Optional[Student]:
        idx = self._find_index(student_id)
        return self._cache[idx] if idx is not None else None

    def add_student(self, student: Student) -> None:
        if self.get_student(student.id):
            raise ValueError(f"Student with id {student.id} already exists")
        self._cache.append(student)
        self._save()
        logger.info("Added student %s %s (%s)", student.first_name, student.last_name, student.id)

    def update_student(self, student_id: str, **fields) -> bool:
        s = self.get_student(student_id)
        if not s:
            return False
        updated = False
        for key, value in fields.items():
            if hasattr(s, key) and key not in {"id", "created_at"}:
                setattr(s, key, value)
                updated = True
        if updated:
            from datetime import datetime
            s.updated_at = datetime.utcnow().isoformat(timespec="seconds") + "Z"
            self._save()
            logger.info("Updated student %s", student_id)
        return updated

    def delete_student(self, student_id: str) -> bool:
        idx = self._find_index(student_id)
        if idx is None:
            return False
        removed = self._cache.pop(idx)
        self._save()
        logger.info("Deleted student %s %s (%s)", removed.first_name, removed.last_name, removed.id)
        return True

"""
Модуль работы с базой данных SQLite.
"""

import sqlite3
from pathlib import Path
from typing import List, Optional, Tuple

from app.models import Classroom, Group, Lesson, Teacher


class Database:
    """Класс для работы с SQLite-базой данных расписания."""

    def __init__(self, db_path: str = "data/schedule.db") -> None:
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._create_tables()

    def _get_connection(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        return conn

    def _create_tables(self) -> None:
        with self._get_connection() as conn:
            conn.executescript(
                """
                CREATE TABLE IF NOT EXISTS groups (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL UNIQUE,
                    course INTEGER NOT NULL CHECK(course BETWEEN 1 AND 4),
                    specialty TEXT NOT NULL
                );

                CREATE TABLE IF NOT EXISTS teachers (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    full_name TEXT NOT NULL,
                    department TEXT NOT NULL,
                    position TEXT NOT NULL
                );

                CREATE TABLE IF NOT EXISTS classrooms (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    number TEXT NOT NULL UNIQUE,
                    capacity INTEGER NOT NULL CHECK(capacity > 0),
                    building TEXT NOT NULL
                );

                CREATE TABLE IF NOT EXISTS lessons (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    group_id INTEGER NOT NULL,
                    teacher_id INTEGER NOT NULL,
                    classroom_id INTEGER NOT NULL,
                    subject TEXT NOT NULL,
                    day_of_week INTEGER NOT NULL CHECK(day_of_week BETWEEN 1 AND 6),
                    pair_number INTEGER NOT NULL CHECK(pair_number BETWEEN 1 AND 6),
                    week_type TEXT NOT NULL CHECK(week_type IN ('all', 'odd', 'even')),
                    FOREIGN KEY (group_id) REFERENCES groups(id) ON DELETE CASCADE,
                    FOREIGN KEY (teacher_id) REFERENCES teachers(id) ON DELETE CASCADE,
                    FOREIGN KEY (classroom_id) REFERENCES classrooms(id) ON DELETE CASCADE
                );
                """
            )

    # ---------- Groups ----------
    def add_group(self, group: Group) -> int:
        with self._get_connection() as conn:
            cur = conn.execute(
                "INSERT INTO groups (name, course, specialty) VALUES (?, ?, ?)",
                (group.name, group.course, group.specialty),
            )
            return cur.lastrowid

    def get_groups(self) -> List[Group]:
        with self._get_connection() as conn:
            rows = conn.execute("SELECT * FROM groups ORDER BY name").fetchall()
            return [Group(**dict(r)) for r in rows]

    def get_group(self, group_id: int) -> Optional[Group]:
        with self._get_connection() as conn:
            row = conn.execute(
                "SELECT * FROM groups WHERE id = ?", (group_id,)
            ).fetchone()
            return Group(**dict(row)) if row else None

    def update_group(self, group: Group) -> None:
        with self._get_connection() as conn:
            conn.execute(
                "UPDATE groups SET name=?, course=?, specialty=? WHERE id=?",
                (group.name, group.course, group.specialty, group.id),
            )

    def delete_group(self, group_id: int) -> None:
        with self._get_connection() as conn:
            conn.execute("DELETE FROM groups WHERE id = ?", (group_id,))

    # ---------- Teachers ----------
    def add_teacher(self, teacher: Teacher) -> int:
        with self._get_connection() as conn:
            cur = conn.execute(
                "INSERT INTO teachers (full_name, department, position) VALUES (?, ?, ?)",
                (teacher.full_name, teacher.department, teacher.position),
            )
            return cur.lastrowid

    def get_teachers(self) -> List[Teacher]:
        with self._get_connection() as conn:
            rows = conn.execute(
                "SELECT * FROM teachers ORDER BY full_name"
            ).fetchall()
            return [Teacher(**dict(r)) for r in rows]

    def get_teacher(self, teacher_id: int) -> Optional[Teacher]:
        with self._get_connection() as conn:
            row = conn.execute(
                "SELECT * FROM teachers WHERE id = ?", (teacher_id,)
            ).fetchone()
            return Teacher(**dict(row)) if row else None

    def update_teacher(self, teacher: Teacher) -> None:
        with self._get_connection() as conn:
            conn.execute(
                "UPDATE teachers SET full_name=?, department=?, position=? WHERE id=?",
                (teacher.full_name, teacher.department, teacher.position, teacher.id),
            )

    def delete_teacher(self, teacher_id: int) -> None:
        with self._get_connection() as conn:
            conn.execute("DELETE FROM teachers WHERE id = ?", (teacher_id,))

    # ---------- Classrooms ----------
    def add_classroom(self, classroom: Classroom) -> int:
        with self._get_connection() as conn:
            cur = conn.execute(
                "INSERT INTO classrooms (number, capacity, building) VALUES (?, ?, ?)",
                (classroom.number, classroom.capacity, classroom.building),
            )
            return cur.lastrowid

    def get_classrooms(self) -> List[Classroom]:
        with self._get_connection() as conn:
            rows = conn.execute(
                "SELECT * FROM classrooms ORDER BY number"
            ).fetchall()
            return [Classroom(**dict(r)) for r in rows]

    def get_classroom(self, classroom_id: int) -> Optional[Classroom]:
        with self._get_connection() as conn:
            row = conn.execute(
                "SELECT * FROM classrooms WHERE id = ?", (classroom_id,)
            ).fetchone()
            return Classroom(**dict(row)) if row else None

    def update_classroom(self, classroom: Classroom) -> None:
        with self._get_connection() as conn:
            conn.execute(
                "UPDATE classrooms SET number=?, capacity=?, building=? WHERE id=?",
                (classroom.number, classroom.capacity, classroom.building, classroom.id),
            )

    def delete_classroom(self, classroom_id: int) -> None:
        with self._get_connection() as conn:
            conn.execute("DELETE FROM classrooms WHERE id = ?", (classroom_id,))

    # ---------- Lessons ----------
    def add_lesson(self, lesson: Lesson) -> int:
        with self._get_connection() as conn:
            cur = conn.execute(
                """
                INSERT INTO lessons
                (group_id, teacher_id, classroom_id, subject,
                 day_of_week, pair_number, week_type)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    lesson.group_id,
                    lesson.teacher_id,
                    lesson.classroom_id,
                    lesson.subject,
                    lesson.day_of_week,
                    lesson.pair_number,
                    lesson.week_type,
                ),
            )
            return cur.lastrowid

    def get_lessons(self) -> List[Lesson]:
        with self._get_connection() as conn:
            rows = conn.execute(
                "SELECT * FROM lessons ORDER BY day_of_week, pair_number"
            ).fetchall()
            return [Lesson(**dict(r)) for r in rows]

    def get_lesson(self, lesson_id: int) -> Optional[Lesson]:
        with self._get_connection() as conn:
            row = conn.execute(
                "SELECT * FROM lessons WHERE id = ?", (lesson_id,)
            ).fetchone()
            return Lesson(**dict(row)) if row else None

    def update_lesson(self, lesson: Lesson) -> None:
        with self._get_connection() as conn:
            conn.execute(
                """
                UPDATE lessons SET
                    group_id=?, teacher_id=?, classroom_id=?, subject=?,
                    day_of_week=?, pair_number=?, week_type=?
                WHERE id=?
                """,
                (
                    lesson.group_id,
                    lesson.teacher_id,
                    lesson.classroom_id,
                    lesson.subject,
                    lesson.day_of_week,
                    lesson.pair_number,
                    lesson.week_type,
                    lesson.id,
                ),
            )

    def delete_lesson(self, lesson_id: int) -> None:
        with self._get_connection() as conn:
            conn.execute("DELETE FROM lessons WHERE id = ?", (lesson_id,))

    def find_conflicts(
        self,
        day_of_week: int,
        pair_number: int,
        week_type: str,
        teacher_id: Optional[int] = None,
        classroom_id: Optional[int] = None,
        group_id: Optional[int] = None,
        exclude_lesson_id: Optional[int] = None,
    ) -> List[Tuple[str, Lesson]]:
        """
        Поиск конфликтов расписания.
        Возвращает список (тип_конфликта, занятие).
        """
        conflicts: List[Tuple[str, Lesson]] = []
        with self._get_connection() as conn:
            query = """
                SELECT * FROM lessons
                WHERE day_of_week = ? AND pair_number = ?
                  AND (week_type = 'all' OR week_type = ? OR ? = 'all')
            """
            params: list = [day_of_week, pair_number, week_type, week_type]
            if exclude_lesson_id:
                query += " AND id != ?"
                params.append(exclude_lesson_id)

            rows = conn.execute(query, params).fetchall()
            for row in rows:
                lesson = Lesson(**dict(row))
                if teacher_id and lesson.teacher_id == teacher_id:
                    conflicts.append(("Преподаватель занят", lesson))
                if classroom_id and lesson.classroom_id == classroom_id:
                    conflicts.append(("Аудитория занята", lesson))
                if group_id and lesson.group_id == group_id:
                    conflicts.append(("Группа занята", lesson))
        return conflicts

    def search_lessons(
        self,
        subject: Optional[str] = None,
        group_id: Optional[int] = None,
        teacher_id: Optional[int] = None,
        day_of_week: Optional[int] = None,
    ) -> List[Lesson]:
        """Поиск и фильтрация занятий."""
        conditions = []
        params: list = []
        if subject:
            conditions.append("subject LIKE ?")
            params.append(f"%{subject}%")
        if group_id:
            conditions.append("group_id = ?")
            params.append(group_id)
        if teacher_id:
            conditions.append("teacher_id = ?")
            params.append(teacher_id)
        if day_of_week:
            conditions.append("day_of_week = ?")
            params.append(day_of_week)

        query = "SELECT * FROM lessons"
        if conditions:
            query += " WHERE " + " AND ".join(conditions)
        query += " ORDER BY day_of_week, pair_number"

        with self._get_connection() as conn:
            rows = conn.execute(query, params).fetchall()
            return [Lesson(**dict(r)) for r in rows]

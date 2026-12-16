"""
Модели данных для системы электронного расписания занятий.
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class Group:
    """Учебная группа."""
    id: Optional[int]
    name: str
    course: int
    specialty: str

    def __str__(self) -> str:
        return f"{self.name} ({self.course} курс, {self.specialty})"


@dataclass
class Teacher:
    """Преподаватель."""
    id: Optional[int]
    full_name: str
    department: str
    position: str

    def __str__(self) -> str:
        return f"{self.full_name} ({self.position}, {self.department})"


@dataclass
class Classroom:
    """Аудитория."""
    id: Optional[int]
    number: str
    capacity: int
    building: str

    def __str__(self) -> str:
        return f"Ауд. {self.number} ({self.building}, {self.capacity} мест)"


@dataclass
class Lesson:
    """Занятие в расписании."""
    id: Optional[int]
    group_id: int
    teacher_id: int
    classroom_id: int
    subject: str
    day_of_week: int  # 1=Пн ... 6=Сб
    pair_number: int  # 1..6
    week_type: str    # "all", "odd", "even"

    DAYS = {
        1: "Понедельник",
        2: "Вторник",
        3: "Среда",
        4: "Четверг",
        5: "Пятница",
        6: "Суббота",
    }

    def day_name(self) -> str:
        return self.DAYS.get(self.day_of_week, "Неизвестно")

    def __str__(self) -> str:
        return (
            f"{self.subject} | {self.day_name()} | "
            f"пара {self.pair_number} | неделя: {self.week_type}"
        )

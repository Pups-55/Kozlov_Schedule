"""
Бизнес-логика системы электронного расписания.
"""

from typing import List, Optional, Tuple

from app.database import Database
from app.models import Classroom, Group, Lesson, Teacher
from app import validators


class ScheduleService:
    """Сервис управления расписанием занятий."""

    def __init__(self, db: Optional[Database] = None) -> None:
        self.db = db or Database()

    # ---------- Groups ----------
    def create_group(self, name: str, course: int, specialty: str) -> Tuple[bool, str, Optional[int]]:
        ok, msg = validators.validate_group_name(name)
        if not ok:
            return False, msg, None
        ok, msg = validators.validate_course(course)
        if not ok:
            return False, msg, None
        if not specialty.strip():
            return False, "Специальность не может быть пустой", None
        try:
            group_id = self.db.add_group(Group(None, name.strip(), course, specialty.strip()))
            return True, "Группа успешно добавлена", group_id
        except Exception as e:
            return False, f"Ошибка при добавлении группы: {e}", None

    def list_groups(self) -> List[Group]:
        return self.db.get_groups()

    def update_group(self, group_id: int, name: str, course: int, specialty: str) -> Tuple[bool, str]:
        group = self.db.get_group(group_id)
        if not group:
            return False, "Группа не найдена"
        ok, msg = validators.validate_group_name(name)
        if not ok:
            return False, msg
        ok, msg = validators.validate_course(course)
        if not ok:
            return False, msg
        group.name = name.strip()
        group.course = course
        group.specialty = specialty.strip()
        self.db.update_group(group)
        return True, "Группа обновлена"

    def delete_group(self, group_id: int) -> Tuple[bool, str]:
        if not self.db.get_group(group_id):
            return False, "Группа не найдена"
        self.db.delete_group(group_id)
        return True, "Группа удалена"

    # ---------- Teachers ----------
    def create_teacher(self, full_name: str, department: str, position: str) -> Tuple[bool, str, Optional[int]]:
        ok, msg = validators.validate_teacher_name(full_name)
        if not ok:
            return False, msg, None
        if not department.strip() or not position.strip():
            return False, "Кафедра и должность обязательны", None
        try:
            tid = self.db.add_teacher(
                Teacher(None, full_name.strip(), department.strip(), position.strip())
            )
            return True, "Преподаватель добавлен", tid
        except Exception as e:
            return False, f"Ошибка: {e}", None

    def list_teachers(self) -> List[Teacher]:
        return self.db.get_teachers()

    def update_teacher(self, teacher_id: int, full_name: str, department: str, position: str) -> Tuple[bool, str]:
        teacher = self.db.get_teacher(teacher_id)
        if not teacher:
            return False, "Преподаватель не найден"
        ok, msg = validators.validate_teacher_name(full_name)
        if not ok:
            return False, msg
        teacher.full_name = full_name.strip()
        teacher.department = department.strip()
        teacher.position = position.strip()
        self.db.update_teacher(teacher)
        return True, "Данные преподавателя обновлены"

    def delete_teacher(self, teacher_id: int) -> Tuple[bool, str]:
        if not self.db.get_teacher(teacher_id):
            return False, "Преподаватель не найден"
        self.db.delete_teacher(teacher_id)
        return True, "Преподаватель удалён"

    # ---------- Classrooms ----------
    def create_classroom(self, number: str, capacity: int, building: str) -> Tuple[bool, str, Optional[int]]:
        ok, msg = validators.validate_classroom_number(number)
        if not ok:
            return False, msg, None
        ok, msg = validators.validate_capacity(capacity)
        if not ok:
            return False, msg, None
        if not building.strip():
            return False, "Корпус не может быть пустым", None
        try:
            cid = self.db.add_classroom(
                Classroom(None, number.strip(), capacity, building.strip())
            )
            return True, "Аудитория добавлена", cid
        except Exception as e:
            return False, f"Ошибка: {e}", None

    def list_classrooms(self) -> List[Classroom]:
        return self.db.get_classrooms()

    def update_classroom(self, classroom_id: int, number: str, capacity: int, building: str) -> Tuple[bool, str]:
        room = self.db.get_classroom(classroom_id)
        if not room:
            return False, "Аудитория не найдена"
        ok, msg = validators.validate_classroom_number(number)
        if not ok:
            return False, msg
        ok, msg = validators.validate_capacity(capacity)
        if not ok:
            return False, msg
        room.number = number.strip()
        room.capacity = capacity
        room.building = building.strip()
        self.db.update_classroom(room)
        return True, "Аудитория обновлена"

    def delete_classroom(self, classroom_id: int) -> Tuple[bool, str]:
        if not self.db.get_classroom(classroom_id):
            return False, "Аудитория не найдена"
        self.db.delete_classroom(classroom_id)
        return True, "Аудитория удалена"

    # ---------- Lessons ----------
    def create_lesson(
        self,
        group_id: int,
        teacher_id: int,
        classroom_id: int,
        subject: str,
        day_of_week: int,
        pair_number: int,
        week_type: str = "all",
    ) -> Tuple[bool, str, Optional[int]]:
        ok, msg = validators.validate_subject(subject)
        if not ok:
            return False, msg, None
        ok, msg = validators.validate_day_of_week(day_of_week)
        if not ok:
            return False, msg, None
        ok, msg = validators.validate_pair_number(pair_number)
        if not ok:
            return False, msg, None
        ok, msg = validators.validate_week_type(week_type)
        if not ok:
            return False, msg, None

        if not self.db.get_group(group_id):
            return False, "Группа не найдена", None
        if not self.db.get_teacher(teacher_id):
            return False, "Преподаватель не найден", None
        if not self.db.get_classroom(classroom_id):
            return False, "Аудитория не найдена", None

        conflicts = self.db.find_conflicts(
            day_of_week, pair_number, week_type,
            teacher_id=teacher_id,
            classroom_id=classroom_id,
            group_id=group_id,
        )
        if conflicts:
            reasons = "; ".join(c[0] for c in conflicts)
            return False, f"Конфликт расписания: {reasons}", None

        try:
            lid = self.db.add_lesson(
                Lesson(
                    None, group_id, teacher_id, classroom_id,
                    subject.strip(), day_of_week, pair_number, week_type
                )
            )
            return True, "Занятие добавлено в расписание", lid
        except Exception as e:
            return False, f"Ошибка: {e}", None

    def list_lessons(self) -> List[Lesson]:
        return self.db.get_lessons()

    def search_lessons(
        self,
        subject: Optional[str] = None,
        group_id: Optional[int] = None,
        teacher_id: Optional[int] = None,
        day_of_week: Optional[int] = None,
    ) -> List[Lesson]:
        return self.db.search_lessons(subject, group_id, teacher_id, day_of_week)

    def delete_lesson(self, lesson_id: int) -> Tuple[bool, str]:
        if not self.db.get_lesson(lesson_id):
            return False, "Занятие не найдено"
        self.db.delete_lesson(lesson_id)
        return True, "Занятие удалено"

    def get_lesson_details(self, lesson: Lesson) -> dict:
        """Возвращает подробную информацию о занятии."""
        group = self.db.get_group(lesson.group_id)
        teacher = self.db.get_teacher(lesson.teacher_id)
        classroom = self.db.get_classroom(lesson.classroom_id)
        return {
            "id": lesson.id,
            "subject": lesson.subject,
            "day": lesson.day_name(),
            "pair": lesson.pair_number,
            "week": lesson.week_type,
            "group": str(group) if group else "—",
            "teacher": str(teacher) if teacher else "—",
            "classroom": str(classroom) if classroom else "—",
        }

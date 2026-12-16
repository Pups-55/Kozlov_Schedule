"""
Модуль проверки входных данных.
"""

from typing import Tuple


def validate_group_name(name: str) -> Tuple[bool, str]:
    name = name.strip()
    if not name:
        return False, "Название группы не может быть пустым"
    if len(name) < 2:
        return False, "Название группы слишком короткое"
    return True, ""


def validate_course(course: int) -> Tuple[bool, str]:
    if not isinstance(course, int) or course < 1 or course > 4:
        return False, "Курс должен быть числом от 1 до 4"
    return True, ""


def validate_teacher_name(full_name: str) -> Tuple[bool, str]:
    full_name = full_name.strip()
    if not full_name:
        return False, "ФИО преподавателя не может быть пустым"
    parts = full_name.split()
    if len(parts) < 2:
        return False, "Укажите фамилию и имя"
    return True, ""


def validate_classroom_number(number: str) -> Tuple[bool, str]:
    number = number.strip()
    if not number:
        return False, "Номер аудитории не может быть пустым"
    return True, ""


def validate_capacity(capacity: int) -> Tuple[bool, str]:
    if not isinstance(capacity, int) or capacity <= 0:
        return False, "Вместимость должна быть положительным числом"
    return True, ""


def validate_subject(subject: str) -> Tuple[bool, str]:
    subject = subject.strip()
    if not subject:
        return False, "Название дисциплины не может быть пустым"
    if len(subject) < 2:
        return False, "Название дисциплины слишком короткое"
    return True, ""


def validate_day_of_week(day: int) -> Tuple[bool, str]:
    if day not in range(1, 7):
        return False, "День недели должен быть от 1 (Пн) до 6 (Сб)"
    return True, ""


def validate_pair_number(pair: int) -> Tuple[bool, str]:
    if pair not in range(1, 7):
        return False, "Номер пары должен быть от 1 до 6"
    return True, ""


def validate_week_type(week_type: str) -> Tuple[bool, str]:
    if week_type not in ("all", "odd", "even"):
        return False, "Тип недели: all, odd или even"
    return True, ""

"""
Тесты модуля валидации.
"""

from app import validators


def test_validate_group_name_ok():
    ok, _ = validators.validate_group_name("ИС-21")
    assert ok is True


def test_validate_group_name_empty():
    ok, msg = validators.validate_group_name("  ")
    assert ok is False


def test_validate_course_ok():
    ok, _ = validators.validate_course(2)
    assert ok is True


def test_validate_course_invalid():
    ok, _ = validators.validate_course(0)
    assert ok is False
    ok, _ = validators.validate_course(5)
    assert ok is False


def test_validate_teacher_name_ok():
    ok, _ = validators.validate_teacher_name("Иванов Иван")
    assert ok is True


def test_validate_teacher_name_short():
    ok, _ = validators.validate_teacher_name("Иванов")
    assert ok is False


def test_validate_subject_ok():
    ok, _ = validators.validate_subject("Python")
    assert ok is True


def test_validate_day_of_week():
    ok, _ = validators.validate_day_of_week(1)
    assert ok is True
    ok, _ = validators.validate_day_of_week(7)
    assert ok is False


def test_validate_week_type():
    ok, _ = validators.validate_week_type("all")
    assert ok is True
    ok, _ = validators.validate_week_type("odd")
    assert ok is True
    ok, _ = validators.validate_week_type("xyz")
    assert ok is False

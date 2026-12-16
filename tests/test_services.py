
"""Автоматизированные тесты бизнес-логики."""

import os
import gc
import tempfile
import pytest

from app.database import Database
from app.services import ScheduleService


@pytest.fixture
def service():
    """Сервис с временной базой данных."""
    fd, path = tempfile.mkstemp(suffix=".db")
    os.close(fd)

    db = Database(path)
    svc = ScheduleService(db)

    try:
        yield svc
    finally:
        del svc
        del db
        gc.collect()
        os.unlink(path)


def test_create_group_success(service):
    ok, msg, gid = service.create_group("ИС-21", 2, "Информационные системы")
    assert ok is True
    assert gid is not None
    groups = service.list_groups()
    assert len(groups) == 1
    assert groups[0].name == "ИС-21"


def test_create_group_empty_name(service):
    ok, msg, gid = service.create_group("", 2, "Специальность")
    assert ok is False
    assert "пустым" in msg.lower() or "короткое" in msg.lower()


def test_create_group_invalid_course(service):
    ok, msg, gid = service.create_group("ИС-21", 5, "Специальность")
    assert ok is False


def test_create_teacher_success(service):
    ok, msg, tid = service.create_teacher("Иванов Иван Иванович", "ИТ", "доцент")
    assert ok is True
    assert tid is not None


def test_create_teacher_short_name(service):
    ok, msg, tid = service.create_teacher("Иванов", "ИТ", "доцент")
    assert ok is False


def test_create_classroom_success(service):
    ok, msg, cid = service.create_classroom("101", 30, "Главный")
    assert ok is True


def test_create_classroom_zero_capacity(service):
    ok, msg, cid = service.create_classroom("101", 0, "Главный")
    assert ok is False


def test_create_lesson_success(service):
    _, _, gid = service.create_group("ИС-21", 2, "ИС")
    _, _, tid = service.create_teacher("Петров П.П.", "ИТ", "преподаватель")
    _, _, cid = service.create_classroom("205", 25, "Главный")
    ok, msg, lid = service.create_lesson(gid, tid, cid, "Python", 1, 1, "all")
    assert ok is True
    assert lid is not None


def test_lesson_conflict_teacher(service):
    _, _, gid1 = service.create_group("ИС-21", 2, "ИС")
    _, _, gid2 = service.create_group("ИС-31", 3, "ИС")
    _, _, tid = service.create_teacher("Петров П.П.", "ИТ", "преподаватель")
    _, _, cid1 = service.create_classroom("205", 25, "Главный")
    _, _, cid2 = service.create_classroom("310", 40, "Б")
    service.create_lesson(gid1, tid, cid1, "Python", 1, 1, "all")
    ok, msg, _ = service.create_lesson(gid2, tid, cid2, "Базы данных", 1, 1, "all")
    assert ok is False
    assert "конфликт" in msg.lower() or "занят" in msg.lower()


def test_lesson_conflict_classroom(service):
    _, _, gid1 = service.create_group("ИС-21", 2, "ИС")
    _, _, gid2 = service.create_group("ИС-31", 3, "ИС")
    _, _, tid1 = service.create_teacher("Петров П.П.", "ИТ", "преподаватель")
    _, _, tid2 = service.create_teacher("Сидоров С.С.", "ИТ", "преподаватель")
    _, _, cid = service.create_classroom("205", 25, "Главный")
    service.create_lesson(gid1, tid1, cid, "Python", 2, 3, "all")
    ok, msg, _ = service.create_lesson(gid2, tid2, cid, "Математика", 2, 3, "all")
    assert ok is False


def test_search_lessons(service):
    _, _, gid = service.create_group("ИС-21", 2, "ИС")
    _, _, tid = service.create_teacher("Петров П.П.", "ИТ", "преподаватель")
    _, _, cid = service.create_classroom("205", 25, "Главный")
    service.create_lesson(gid, tid, cid, "Программирование на Python", 1, 1, "all")
    service.create_lesson(gid, tid, cid, "Базы данных", 2, 2, "all")
    results = service.search_lessons(subject="Python")
    assert len(results) == 1
    assert "Python" in results[0].subject


def test_delete_group(service):
    ok, msg, gid = service.create_group("ИС-21", 2, "ИС")
    assert ok
    ok, msg = service.delete_group(gid)
    assert ok
    assert len(service.list_groups()) == 0

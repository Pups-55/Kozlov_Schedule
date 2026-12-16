#!/usr/bin/env python3
"""
Точка входа в приложение «Электронное расписание занятий».
УП.01 — Учебная практика
Студент: Козлов Максим Николаевич
Вариант 14
"""

from app.interface import ConsoleInterface


def main() -> None:
    app = ConsoleInterface()
    app.run()


if __name__ == "__main__":
    main()

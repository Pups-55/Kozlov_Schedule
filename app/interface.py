"""
Консольный пользовательский интерфейс системы электронного расписания.
"""

from app.services import ScheduleService


class ConsoleInterface:
    """Консольный интерфейс приложения."""

    def __init__(self) -> None:
        self.service = ScheduleService()

    def run(self) -> None:
        print("=" * 60)
        print("  ЭЛЕКТРОННОЕ РАСПИСАНИЕ ЗАНЯТИЙ")
        print("  УП.01 — Учебная практика | Козлов М.Н.")
        print("=" * 60)

        while True:
            self._print_menu()
            choice = input("\nВыберите действие: ").strip()
            if choice == "0":
                print("Выход из программы. До свидания!")
                break
            self._handle_choice(choice)

    def _print_menu(self) -> None:
        print("\n--- ГЛАВНОЕ МЕНЮ ---")
        print("1.  Группы          — список / добавить / изменить / удалить")
        print("2.  Преподаватели   — список / добавить / изменить / удалить")
        print("3.  Аудитории       — список / добавить / изменить / удалить")
        print("4.  Расписание      — список / добавить / удалить")
        print("5.  Поиск занятий")
        print("6.  Заполнить демо-данными")
        print("0.  Выход")

    def _handle_choice(self, choice: str) -> None:
        handlers = {
            "1": self._menu_groups,
            "2": self._menu_teachers,
            "3": self._menu_classrooms,
            "4": self._menu_lessons,
            "5": self._search_lessons,
            "6": self._seed_demo,
        }
        handler = handlers.get(choice)
        if handler:
            handler()
        else:
            print("Неверный выбор. Попробуйте снова.")

    # ---------- Groups ----------
    def _menu_groups(self) -> None:
        print("\n--- ГРУППЫ ---")
        print("1. Список  2. Добавить  3. Изменить  4. Удалить  0. Назад")
        sub = input("Действие: ").strip()
        if sub == "1":
            groups = self.service.list_groups()
            if not groups:
                print("Групп пока нет.")
            for g in groups:
                print(f"  [{g.id}] {g}")
        elif sub == "2":
            name = input("Название группы: ")
            try:
                course = int(input("Курс (1-4): "))
            except ValueError:
                print("Курс должен быть числом.")
                return
            specialty = input("Специальность: ")
            ok, msg, _ = self.service.create_group(name, course, specialty)
            print(msg)
        elif sub == "3":
            try:
                gid = int(input("ID группы: "))
            except ValueError:
                print("Некорректный ID.")
                return
            name = input("Новое название: ")
            try:
                course = int(input("Новый курс: "))
            except ValueError:
                print("Курс должен быть числом.")
                return
            specialty = input("Новая специальность: ")
            ok, msg = self.service.update_group(gid, name, course, specialty)
            print(msg)
        elif sub == "4":
            try:
                gid = int(input("ID группы для удаления: "))
            except ValueError:
                print("Некорректный ID.")
                return
            ok, msg = self.service.delete_group(gid)
            print(msg)

    # ---------- Teachers ----------
    def _menu_teachers(self) -> None:
        print("\n--- ПРЕПОДАВАТЕЛИ ---")
        print("1. Список  2. Добавить  3. Изменить  4. Удалить  0. Назад")
        sub = input("Действие: ").strip()
        if sub == "1":
            teachers = self.service.list_teachers()
            if not teachers:
                print("Преподавателей пока нет.")
            for t in teachers:
                print(f"  [{t.id}] {t}")
        elif sub == "2":
            full_name = input("ФИО: ")
            department = input("Кафедра: ")
            position = input("Должность: ")
            ok, msg, _ = self.service.create_teacher(full_name, department, position)
            print(msg)
        elif sub == "3":
            try:
                tid = int(input("ID преподавателя: "))
            except ValueError:
                print("Некорректный ID.")
                return
            full_name = input("Новое ФИО: ")
            department = input("Новая кафедра: ")
            position = input("Новая должность: ")
            ok, msg = self.service.update_teacher(tid, full_name, department, position)
            print(msg)
        elif sub == "4":
            try:
                tid = int(input("ID преподавателя для удаления: "))
            except ValueError:
                print("Некорректный ID.")
                return
            ok, msg = self.service.delete_teacher(tid)
            print(msg)

    # ---------- Classrooms ----------
    def _menu_classrooms(self) -> None:
        print("\n--- АУДИТОРИИ ---")
        print("1. Список  2. Добавить  3. Изменить  4. Удалить  0. Назад")
        sub = input("Действие: ").strip()
        if sub == "1":
            rooms = self.service.list_classrooms()
            if not rooms:
                print("Аудиторий пока нет.")
            for r in rooms:
                print(f"  [{r.id}] {r}")
        elif sub == "2":
            number = input("Номер аудитории: ")
            try:
                capacity = int(input("Вместимость: "))
            except ValueError:
                print("Вместимость должна быть числом.")
                return
            building = input("Корпус: ")
            ok, msg, _ = self.service.create_classroom(number, capacity, building)
            print(msg)
        elif sub == "3":
            try:
                cid = int(input("ID аудитории: "))
            except ValueError:
                print("Некорректный ID.")
                return
            number = input("Новый номер: ")
            try:
                capacity = int(input("Новая вместимость: "))
            except ValueError:
                print("Вместимость должна быть числом.")
                return
            building = input("Новый корпус: ")
            ok, msg = self.service.update_classroom(cid, number, capacity, building)
            print(msg)
        elif sub == "4":
            try:
                cid = int(input("ID аудитории для удаления: "))
            except ValueError:
                print("Некорректный ID.")
                return
            ok, msg = self.service.delete_classroom(cid)
            print(msg)

    # ---------- Lessons ----------
    def _menu_lessons(self) -> None:
        print("\n--- РАСПИСАНИЕ ---")
        print("1. Список  2. Добавить  3. Удалить  0. Назад")
        sub = input("Действие: ").strip()
        if sub == "1":
            lessons = self.service.list_lessons()
            if not lessons:
                print("Занятий пока нет.")
            for les in lessons:
                details = self.service.get_lesson_details(les)
                print(
                    f"  [{details['id']}] {details['subject']} | "
                    f"{details['day']} | пара {details['pair']} | "
                    f"{details['group']} | {details['teacher']} | {details['classroom']}"
                )
        elif sub == "2":
            try:
                group_id = int(input("ID группы: "))
                teacher_id = int(input("ID преподавателя: "))
                classroom_id = int(input("ID аудитории: "))
                subject = input("Дисциплина: ")
                day = int(input("День недели (1=Пн ... 6=Сб): "))
                pair = int(input("Номер пары (1-6): "))
                week = input("Тип недели (all/odd/even) [all]: ").strip() or "all"
            except ValueError:
                print("Ошибка ввода числовых данных.")
                return
            ok, msg, _ = self.service.create_lesson(
                group_id, teacher_id, classroom_id, subject, day, pair, week
            )
            print(msg)
        elif sub == "3":
            try:
                lid = int(input("ID занятия для удаления: "))
            except ValueError:
                print("Некорректный ID.")
                return
            ok, msg = self.service.delete_lesson(lid)
            print(msg)

    def _search_lessons(self) -> None:
        print("\n--- ПОИСК ЗАНЯТИЙ ---")
        subject = input("Дисциплина (или Enter): ").strip() or None
        day_str = input("День недели 1-6 (или Enter): ").strip()
        day = int(day_str) if day_str.isdigit() else None
        results = self.service.search_lessons(subject=subject, day_of_week=day)
        if not results:
            print("Ничего не найдено.")
            return
        for les in results:
            details = self.service.get_lesson_details(les)
            print(
                f"  [{details['id']}] {details['subject']} | "
                f"{details['day']} | пара {details['pair']} | "
                f"{details['group']} | {details['teacher']}"
            )

    def _seed_demo(self) -> None:
        print("\nЗаполнение демо-данными...")
        # Groups
        self.service.create_group("ИС-21", 2, "Информационные системы и программирование")
        self.service.create_group("ИС-31", 3, "Информационные системы и программирование")
        # Teachers
        self.service.create_teacher("Ткачев Павел Сергеевич", "ИТ", "к.ф.н., доцент")
        self.service.create_teacher("Иванова Мария Петровна", "Математика", "ст. преподаватель")
        self.service.create_teacher("Сидоров Алексей Викторович", "ИТ", "преподаватель")
        # Classrooms
        self.service.create_classroom("101", 30, "Главный")
        self.service.create_classroom("205", 25, "Главный")
        self.service.create_classroom("310", 40, "Корпус Б")
        # Lessons
        groups = self.service.list_groups()
        teachers = self.service.list_teachers()
        rooms = self.service.list_classrooms()
        if groups and teachers and rooms:
            self.service.create_lesson(
                groups[0].id, teachers[0].id, rooms[0].id,
                "Программирование на Python", 1, 1, "all"
            )
            self.service.create_lesson(
                groups[0].id, teachers[1].id, rooms[1].id,
                "Математический анализ", 1, 2, "all"
            )
            self.service.create_lesson(
                groups[1].id, teachers[2].id, rooms[2].id,
                "Базы данных", 2, 3, "odd"
            )
            self.service.create_lesson(
                groups[1].id, teachers[0].id, rooms[0].id,
                "Разработка ПО", 3, 1, "even"
            )
        print("Демо-данные успешно добавлены.")

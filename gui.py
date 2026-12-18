from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QMessageBox,
    QTableWidgetItem,
)
from ui_fitness_planner import Ui_FitnessPlannerWindow

from services import (
    Planner,
    StorageError,
    ValidationError,
    format_date,
    today_text,
)

MAX_SHOWN_WARNINGS = 8
DEBUG_MODE = False


class PlannerApp(QMainWindow):


    def __init__(self, planner):
        super().__init__()
        self.planner = planner
        self.query = ""
        self.selected_index = None
        self._week_view = None
        self._visible_indices = []

        # Форма генерується з fitness_planner.ui (вікно, стилі, віджети).
        self.ui = Ui_FitnessPlannerWindow()
        self.ui.setupUi(self)

        self._get_controls()
        self._set_start_values()
        self._connect_signals()
        self.refresh_table()

        if self.planner.warnings:
            self.show_load_warnings()

    def _get_controls(self):
        # Усі елементи створюються у ui_fitness_planner.py (з .ui).
        self.day_field = self.ui.dayField
        self.exercise_field = self.ui.exerciseField
        self.duration_field = self.ui.durationField
        self.reps_field = self.ui.repsField
        self.done_checkbox = self.ui.doneCheckbox

        self.search_field = self.ui.searchField
        self.week_field = self.ui.weekField

        self.table = self.ui.workoutsTable
        self.table_info = self.ui.tableInfo
        self.summary_text = self.ui.summaryText
        self.progress_bar = self.ui.progressBar
        self.progress_text = self.ui.progressText
        self.status_text = self.ui.statusText

        self.add_button = self.ui.addButton
        self.clear_button = self.ui.clearButton
        self.search_button = self.ui.searchButton
        self.show_all_button = self.ui.showAllButton
        self.toggle_button = self.ui.toggleButton
        self.delete_button = self.ui.deleteButton
        self.summary_button = self.ui.summaryButton
        self.plan_button = self.ui.planButton

    def _set_start_values(self):
        # Лише дані, що залежать від поточної дати; решту задає Qt Designer.
        self.day_field.setText(today_text())
        self.week_field.setText(today_text())

    def _connect_signals(self):
        self.add_button.clicked.connect(self.on_add)
        self.clear_button.clicked.connect(self.clear_form)
        self.search_button.clicked.connect(self.on_search)
        self.search_field.returnPressed.connect(self.on_search)
        self.show_all_button.clicked.connect(self.on_show_all)
        self.toggle_button.clicked.connect(self.on_toggle)
        self.delete_button.clicked.connect(self.on_delete)
        self.summary_button.clicked.connect(self.on_week_summary)
        self.plan_button.clicked.connect(self.on_plan_vs_fact)
        self.table.itemSelectionChanged.connect(self.on_row_select)

    # Повідомлення
    def show_message(self, title, message, icon=QMessageBox.Icon.Information):
        QMessageBox(icon, title, message, QMessageBox.StandardButton.Ok, self).exec()

    def show_error(self, message):
        self.status_text.setText("Помилка: " + message)
        self.show_message("Помилка", message, QMessageBox.Icon.Critical)

    def show_load_warnings(self):
        warnings = self.planner.warnings
        if not warnings:
            return
        message = "\n".join(warnings[:MAX_SHOWN_WARNINGS])
        extra = len(warnings) - MAX_SHOWN_WARNINGS
        if extra > 0:
            message += f"\n…та ще {extra}."
        self.status_text.setText(
            f"Попереджень під час завантаження: {len(warnings)}"
        )
        self.show_message(
            "Файл даних завантажено з попередженнями",
            message,
            QMessageBox.Icon.Warning,
        )

    def handle_error(self, error):
        if DEBUG_MODE:
            breakpoint()
        self.show_error(str(error))

    # Таблиця та форма
    def refresh_table(self):
        rows = self.planner.rows(self.query)
        self.table.setRowCount(len(rows))
        self._visible_indices = []

        for row_number, (index, workout) in enumerate(rows):
            self._visible_indices.append(index)
            values = [
                format_date(workout.day),
                workout.exercise,
                str(workout.duration),
                str(workout.reps),
                "✓ Виконано" if workout.done else "Заплановано",
            ]
            for column, value in enumerate(values):
                self.table.setItem(row_number, column, QTableWidgetItem(value))

            self.table.item(row_number, 0).setData(Qt.ItemDataRole.UserRole, index)

        self.table_info.setText(f"Записів: {len(rows)}")
        self.selected_index = None
        self.table.clearSelection()

    def on_row_select(self):
        selected = self.table.selectionModel().selectedRows()
        if not selected:
            self.selected_index = None
            return
        self.selected_index = self._visible_indices[selected[0].row()]

    def clear_form(self, _checked=False, keep_date=False):
        if not keep_date:
            self.day_field.setText(today_text())
        self.exercise_field.clear()
        self.duration_field.setValue(self.duration_field.minimum())
        self.reps_field.setValue(self.reps_field.minimum())
        self.done_checkbox.setChecked(False)

    def selected_record_index(self):
        if self.selected_index is None:
            self.status_text.setText("Спочатку виберіть запис у таблиці.")
            self.show_message(
                "Немає вибору", "Спочатку виберіть запис у таблиці."
            )
            return None
        return self.selected_index

    # Операції користувача
    def on_add(self):
        try:
            workout = self.planner.add(
                self.day_field.text(),
                self.exercise_field.text(),
                str(self.duration_field.value()),
                str(self.reps_field.value()),
                self.done_checkbox.isChecked(),
            )
            search_was_active = bool(self.query)
            self.query = ""
            self.search_field.clear()
            self.clear_form(keep_date=True)
            self.after_data_change()
            message = f"Додано: {format_date(workout.day)} — {workout.exercise}"
            if search_was_active:
                message += ". Пошук скинуто, щоб запис було видно."
            self.status_text.setText(message)
        except (ValidationError, StorageError) as error:
            self.handle_error(error)
        except Exception as error:
            self.handle_error(error)

    def on_toggle(self):
        index = self.selected_record_index()
        if index is None:
            return
        try:
            done = self.planner.toggle(index)
            self.after_data_change()
            self.status_text.setText(
                "Відмічено як виконане." if done
                else "Відмітку виконання знято."
            )
        except (ValidationError, StorageError) as error:
            self.handle_error(error)
        except Exception as error:
            self.handle_error(error)

    def on_delete(self):
        index = self.selected_record_index()
        if index is None:
            return
        workout = self.planner.workouts[index]
        question = (
            f"Видалити вправу «{workout.exercise}» "
            f"від {format_date(workout.day)}?"
        )
        answer = QMessageBox.question(
            self, "Підтвердження видалення", question,
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No, QMessageBox.StandardButton.No
        )
        if answer != QMessageBox.StandardButton.Yes:
            return
        try:
            self.planner.remove(index)
            self.after_data_change()
            self.status_text.setText("Запис видалено.")
        except (ValidationError, StorageError) as error:
            self.handle_error(error)
        except Exception as error:
            self.handle_error(error)

    def on_search(self):
        self.query = self.search_field.text().strip()
        self.refresh_table()
        count = self.table.rowCount()
        self.status_text.setText(
            f"Знайдено записів: {count}" if self.query
            else f"Показано всі записи: {count}"
        )

    def on_show_all(self):
        self.search_field.clear()
        self.query = ""
        self.refresh_table()
        self.status_text.setText(
            f"Показано всі записи: {self.table.rowCount()}"
        )

    # Тижнева статистика
    def render_week(self, kind, date_text):
        if kind == "summary":
            result = self.planner.week_summary(date_text)
            self.summary_text.setText(
                f"Тиждень {format_date(result.start)} – {format_date(result.end)}\n"
                f"Виконано тренувань: {result.done_count}\n"
                f"Сумарна тривалість виконаних: {result.total_minutes} хв"
            )
            self.progress_bar.setValue(0)
            self.progress_bar.setVisible(False)
            self.progress_text.setVisible(False)
        else:
            result = self.planner.plan_vs_fact(date_text)
            self.summary_text.setText(
                f"Тиждень {format_date(result.start)} – {format_date(result.end)} "
                "(виконано / заплановано)\n"
                f"Тренування: {result.done_count} / {result.planned_count} "
                f"({result.count_percent:.1f}%)\n"
                f"Хвилини: {result.done_minutes} / {result.planned_minutes} "
                f"({result.minutes_percent:.1f}%)\n"
                f"Повторення: {result.done_reps} / {result.planned_reps} "
                f"({result.reps_percent:.1f}%)"
            )
            self.progress_bar.setValue(round(result.minutes_percent))
            self.progress_bar.setVisible(True)
            self.progress_text.setText(
                f"Виконання плану: {result.minutes_percent:.1f}% за хвилинами"
            )
            self.progress_text.setVisible(True)
        self._week_view = (kind, date_text)

    def after_data_change(self):
        self.refresh_table()
        if self._week_view:
            try:
                self.render_week(*self._week_view)
            except (ValidationError, StorageError) as error:
                self.handle_error(error)

    def on_week_summary(self):
        try:
            self.render_week("summary", self.week_field.text())
            self.status_text.setText("Підсумок тижня обчислено.")
        except (ValidationError, StorageError) as error:
            self.handle_error(error)
        except Exception as error:
            self.handle_error(error)

    def on_plan_vs_fact(self):
        try:
            self.render_week("plan", self.week_field.text())
            self.status_text.setText(
                "План і факт порівняно за тренуваннями та хвилинами."
            )
        except (ValidationError, StorageError) as error:
            self.handle_error(error)
        except Exception as error:
            self.handle_error(error)


def run_app():
    app = QApplication.instance() or QApplication([])
    try:
        planner = Planner()
        window = PlannerApp(planner)
    except (StorageError, RuntimeError) as error:
        QMessageBox.critical(None, "Помилка запуску", str(error))
        return
    window.show()
    app.exec()

# Фітнес-планувальник — PySide6 + Qt Designer

Це Qt-версія проєкту [Fitness Planner на Flet](https://github.com/ivo322/fitness-planner):
настільний застосунок для планування тренувань, пошуку та тижневої аналітики «План і факт».

## Як це влаштовано
- `fitness_planner.ui` — форма, яку редагуєте в Qt Designer.
- `ui_fitness_planner.py` — Python-файл форми, генерується з `.ui`.
- `gui.py` — лише дії: додати, видалити, знайти, змінити статус, розрахувати статистику (збереження даних робить `services.py` → `storage.py`).
- `services.py`, `models.py`, `storage.py` — окрема логіка програми, розрахунки та збереження даних.
- `main.py` — запуск.

Увесь зовнішній вигляд задається у `fitness_planner.ui`: заголовок і розмір вікна,
кольори та фон, кнопки, їхні назви та розташування, поля введення, таблиця (колонки,
виділення рядків, чергування кольорів), прогрес-бар.

Спільної теми немає: кожен елемент має власну властивість `styleSheet`
(у Qt Designer: виберіть елемент → Редактор властивостей → `styleSheet` → «...»).
Тому кожну кнопку, поле чи блок можна змінювати окремо. Наприклад, щоб зробити
«План і факт» червоною, відкрийте `styleSheet` кнопки `planButton` і змініть
`background-color`, `border` та кольори для `:hover` / `:pressed`.
Лише фон вікна задається у `styleSheet` самого вікна `FitnessPlannerWindow`.

Важливо: не редагуйте `ui_fitness_planner.py` вручну. Після кожної зміни `.ui`
перегенеруйте його командою нижче. `gui.py` і логіку `services.py` змінювати
не потрібно, якщо ви лише пересуваєте елементи, змінюєте кольори, розміри або
тексти у формі. Діапазони полів «Тривалість» і «Повторення» теж беруться з форми,
тому при зміні меж у Designer змініть і константи в `models.py`, щоб перевірка
даних збігалася з полями.

## Встановлення
У терміналі PyCharm:
```bash
pip install -r requirements.txt
```

## Робота з Qt Designer
1. Відкрийте `fitness_planner.ui` у Qt Designer.
2. Змініть інтерфейс і збережіть файл.
3. Відкрийте Terminal у папці проєкту та виконайте:
```bash
pyside6-uic fitness_planner.ui -o ui_fitness_planner.py
```
4. Запустіть програму:
```bash
python main.py
```

Якщо команда `pyside6-uic` не розпізнається у Windows, виконайте:
```bash
python -m PySide6.scripts.uic fitness_planner.ui -o ui_fitness_planner.py
```

Не змінюйте `objectName` елементів у Qt Designer без відповідних змін у `gui.py`.
Поточні важливі імена: `dayField`, `exerciseField`, `durationField`,
`repsField`, `doneCheckbox`, `searchField`, `weekField`, `workoutsTable`,
`addButton`, `clearButton`, `searchButton`, `showAllButton`, `toggleButton`,
`deleteButton`, `summaryButton`, `planButton`, `summaryText`, `progressBar`,
`progressText`, `tableInfo`, `statusText`.

## Тестування
```bash
python test_services.py
```

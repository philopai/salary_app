Настольное приложение на Python (PyQt5) для расчёта доходной части заработной платы.

Возможности
- Расчёт оклада по тарифному разряду
- Расчёт зарплаты по отработанным дням
- Учёт премии 10%
- Сохранение расчётов в БД SQLite (`harvest.db`)
- Построение графика динамики заработной платы
- Интерактивность графика: клик по столбцу выводит данные в заголовок окна

Требования
- Python 3.10+
- PyQt5 >= 5.15
- matplotlib >= 3.5
- SQLAlchemy >= 2.0
- pytest >= 7.0

Установка и запуск
```bash
git clone https://github.com/твой-логин/salary_app.git
cd salary_app
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python main.py

pytest -v

Структура проекта
main.py — главное окно и вкладки
database.py — модель Record, подключение к SQLite
input_tab.py — вкладка «Ввод данных»
chart_tab.py — вкладка «Диаграмма»
conftest.py, test_*.py — тесты (pytest)
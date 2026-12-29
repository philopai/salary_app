from PyQt5.QtWidgets import QWidget, QVBoxLayout, QComboBox, QPushButton, QLabel, QSpinBox
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from database import session, Record

class ChartTab(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout()

        self.grade_cb = QComboBox()
        self.grade_cb.addItems(["Все", "1", "2", "3", "4"])

        self.year_spin = QSpinBox()
        self.year_spin.setRange(2020, 2030)
        self.year_spin.setValue(2024)

        btn_plot = QPushButton("Динамика заработной платы")
        btn_plot.clicked.connect(self.plot_graph)

        self.figure = Figure()
        self.canvas = FigureCanvas(self.figure)

        layout.addWidget(QLabel("Фильтр по разряду:"))
        layout.addWidget(self.grade_cb)
        layout.addWidget(QLabel("Фильтр по году:"))
        layout.addWidget(self.year_spin)
        layout.addWidget(btn_plot)
        layout.addWidget(self.canvas)
        self.setLayout(layout)

        self.records = []
        self.bars = []
        self.canvas.mpl_connect('button_press_event', self.on_click)
        self.canvas.mpl_connect('motion_notify_event', self.on_hover)

    def plot_graph(self):
        self.figure.clear()
        ax = self.figure.add_subplot(111)

        query = session.query(Record).filter(Record.year == self.year_spin.value())
        if self.grade_cb.currentText() != "Все":
            query = query.filter(Record.grade == int(self.grade_cb.currentText()))
        self.records = query.all()

        if not self.records:
            ax.text(0.5, 0.5, "Нет данных", ha='center')
            self.bars = []
            self.canvas.draw()
            return

        x = list(range(len(self.records)))
        worked = [r.worked_days for r in self.records]
        sick = [r.working_days - r.worked_days for r in self.records]

        self.bars = []
        bars1 = ax.bar([i - 0.2 for i in x], worked, width=0.4, label='Отработано дней')
        bars2 = ax.bar([i + 0.2 for i in x], sick, width=0.4, label='Дни болезни')
        self.bars.extend(bars1)
        self.bars.extend(bars2)

        ax.axhline(32000, color='red', linestyle='--', label='Прошлый месяц (32000)')
        ax.set_title("Динамика заработной платы")
        ax.set_xlabel("Записи")
        ax.set_ylabel("Дни")
        ax.legend()
        self.canvas.draw()

    def on_hover(self, event):
        over_bar = False
        if event.inaxes and self.bars:
            for bar in self.bars:
                contains, _ = bar.contains(event)
                if contains:
                    over_bar = True
                    break
        if over_bar:
            self.canvas.setCursor(Qt.PointingHandCursor)
        else:
            self.canvas.setCursor(Qt.ArrowCursor)

    def on_click(self, event):
        if event.inaxes and self.bars and self.records:
            for i, bar in enumerate(self.bars):
                contains, _ = bar.contains(event)
                if contains:
                    idx = i % len(self.records)
                    r = self.records[idx]
                    self.window().setWindowTitle(
                        f"Разряд: {r.grade} | Год: {r.year} | "
                        f"Отработано: {r.worked_days} | Оклад: {r.oklad:.2f} | З/п: {r.salary:.2f}"
                    )
                    break
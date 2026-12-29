import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTabWidget
from PyQt5.QtWidgets import QLabel
from PyQt5.QtCore import Qt
from input_tab import InputTab
from chart_tab import ChartTab

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Расчёт доходной части заработной платы")
        self.resize(600, 500)

        tabs = QTabWidget()
        tabs.addTab(InputTab(), "Ввод данных")
        tabs.addTab(ChartTab(), "Диаграмма")
        self.name_label = QLabel("Разработчик: Бахметьева А.А.")
        self.name_label.setAlignment(Qt.AlignCenter)
        self.statusBar().addPermanentWidget(self.name_label)
        self.setCentralWidget(tabs)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
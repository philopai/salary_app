import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTabWidget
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
        self.setCentralWidget(tabs)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
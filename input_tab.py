from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QLabel, QComboBox,
                             QSpinBox, QCheckBox, QPushButton, QLineEdit, QMessageBox)
from database import session, Record

class InputTab(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout()

        self.grade_cb = QComboBox()
        self.grade_cb.addItems(["1", "2", "3", "4"])

        self.working_spin = QSpinBox()
        self.working_spin.setRange(0, 31)
        self.working_spin.setValue(21)

        self.worked_spin = QSpinBox()
        self.worked_spin.setRange(0, 31)
        self.worked_spin.setValue(21)

        self.year_spin = QSpinBox()
        self.year_spin.setRange(2020, 2030)
        self.year_spin.setValue(2024)

        self.bonus_cb = QCheckBox("Учесть премию 10%")

        self.oklad_out = QLineEdit()
        self.oklad_out.setReadOnly(True)
        self.salary_out = QLineEdit()
        self.salary_out.setReadOnly(True)

        btn_oklad = QPushButton("Рассчитать оклад")
        btn_salary = QPushButton("Рассчитать з/п")
        btn_save = QPushButton("Сохранить в БД")

        btn_oklad.clicked.connect(self.calc_oklad)
        btn_salary.clicked.connect(self.calc_salary)
        btn_save.clicked.connect(self.save)

        layout.addWidget(QLabel("Тарифный разряд:"))
        layout.addWidget(self.grade_cb)
        layout.addWidget(QLabel("Рабочих дней:"))
        layout.addWidget(self.working_spin)
        layout.addWidget(QLabel("Отработано дней:"))
        layout.addWidget(self.worked_spin)
        layout.addWidget(QLabel("Год:"))
        layout.addWidget(self.year_spin)
        layout.addWidget(self.bonus_cb)
        layout.addWidget(btn_oklad)
        layout.addWidget(self.oklad_out)
        layout.addWidget(btn_salary)
        layout.addWidget(self.salary_out)
        layout.addWidget(btn_save)

        self.setLayout(layout)

    def _check_valid(self):
        working = self.working_spin.value()
        worked = self.worked_spin.value()
        if working <= 0 or worked <= 0 or worked > working:
            QMessageBox.warning(self, "Ошибка", "Проверьте рабочие и отработанные дни!")
            return False
        return True

    def _oklad(self):
        mrot = 15279
        coefs = {1: 1.00, 2: 1.05, 3: 1.10, 4: 1.15}
        grade = int(self.grade_cb.currentText())
        return mrot * coefs[grade]

    def _salary(self):
        oklad = self._oklad()
        working = self.working_spin.value()
        worked = self.worked_spin.value()
        salary = oklad * (worked / working)
        if self.bonus_cb.isChecked():
            salary *= 1.1
        return salary

    def calc_oklad(self):
        if not self._check_valid():
            return
        self.oklad_out.setText(f"{self._oklad():.2f}")

    def calc_salary(self):
        if not self._check_valid():
            return
        self.salary_out.setText(f"{self._salary():.2f}")

    def save(self):
        if not self._check_valid():
            return
        oklad = self._oklad()
        salary = self._salary()
        self.oklad_out.setText(f"{oklad:.2f}")
        self.salary_out.setText(f"{salary:.2f}")

        rec = Record(
            grade=int(self.grade_cb.currentText()),
            year=self.year_spin.value(),
            working_days=self.working_spin.value(),
            worked_days=self.worked_spin.value(),
            oklad=oklad,
            salary=salary,
            bonus=self.bonus_cb.isChecked()
        )
        session.add(rec)
        session.commit()
        QMessageBox.information(self, "Успех", "Запись сохранена в БД!")
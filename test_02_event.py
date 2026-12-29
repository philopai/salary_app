from PyQt5.QtWidgets import QMessageBox, QPushButton
from input_tab import InputTab

def test_click_calc_shows_warning(monkeypatch):
    warnings = []
    monkeypatch.setattr(QMessageBox, 'warning', lambda *a, **kw: warnings.append(a))

    tab = InputTab()
    tab.working_spin.setValue(20)
    tab.worked_spin.setValue(25)

    for btn in tab.findChildren(QPushButton):
        if 'Рассчитать' in btn.text():
            btn.click()
            break

    assert len(warnings) == 1
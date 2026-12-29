from PyQt5.QtWidgets import QMessageBox
from input_tab import InputTab
import database

def test_save_writes_record(monkeypatch):
    monkeypatch.setattr(QMessageBox, 'information', lambda *a, **kw: None)
    tab = InputTab()
    tab.grade_cb.setCurrentText('1')
    tab.year_spin.setValue(2024)
    tab.working_spin.setValue(20)
    tab.worked_spin.setValue(20)
    tab.bonus_cb.setChecked(True)
    tab.save()

    records = database.session.query(database.Record).all()
    assert len(records) == 1
    assert records[0].grade == 1
    assert records[0].year == 2024
    assert round(records[0].salary, 2) == 16806.90
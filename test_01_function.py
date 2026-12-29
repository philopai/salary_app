from input_tab import InputTab

def test_profit_formula():
    tab = InputTab()
    tab.grade_cb.setCurrentText('2')
    assert round(tab._oklad(), 2) == 16042.95

    tab.working_spin.setValue(20)
    tab.worked_spin.setValue(10)
    tab.bonus_cb.setChecked(False)
    assert round(tab._salary(), 2) == 8021.48
from input_tab import InputTab

def test_calc_shows_result_in_label():
    tab = InputTab()
    tab.grade_cb.setCurrentText('1')
    tab.working_spin.setValue(20)
    tab.worked_spin.setValue(20)
    tab.bonus_cb.setChecked(False)
    tab.calc_salary()
    assert '15279.00' in tab.salary_out.text()
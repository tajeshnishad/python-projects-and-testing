from names_function import get_formated_name

def test_first_last_name():
    formatted_name = get_formated_name('simranjit','kaur')
    assert formatted_name == 'Simranjit Kaur'

def test_first_middle_last_name():
    formatted_name = get_formated_name('kilari','kumar','naveen')
    assert formatted_name == "Kilari Naveen Kumar"
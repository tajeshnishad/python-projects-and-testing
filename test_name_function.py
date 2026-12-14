from names_function import get_formated_name

def test_first_last_name():
    formatted_name = get_formated_name('tajesh','nishad')
    assert formatted_name == 'Tajesh Nishad'
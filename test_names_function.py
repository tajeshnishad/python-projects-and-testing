from name_function import get_formated_name
def test_first_last_name():
    formatted_name = get_formated_name('janis','joplin')
    assert formatted_name == 'Janis Joplin'
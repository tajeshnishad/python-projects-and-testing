from city_country_function import city_country

def test_city_country_populatoin():
    formatted_name = city_country('kanker','india',300000)
    assert formatted_name == "Kanker, India - Population 300000"
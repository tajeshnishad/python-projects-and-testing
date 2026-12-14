from city_country_function import city_country

def test_cities():
    formatted_city = city_country("secunderabad",'TELENGANA')
    assert formatted_city == "Secunderabad, Telengana"
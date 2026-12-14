from city_functions import city_country

def test_city_county():
    formated_city_country = city_country("raipur", "india")
    assert formated_city_country == "Raipur, India"

def city_country(city,country,population = None):
    if population != None:
        full_name = f"{city}, {country} - Population {population}"
    else: 
        full_name = f"{city}, {country}"
    return full_name.title()
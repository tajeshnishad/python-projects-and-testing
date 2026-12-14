def get_formated_name(first,last,middle = None ):
    
    if middle != None:
        full_name = f"{first} {middle} {last}"
    else:
        full_name = f"{first} {last}"
    return full_name.title()
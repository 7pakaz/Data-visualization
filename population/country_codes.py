from pygal_maps_world.i18n import COUNTRIES

def get_country_code(country_name):
    '''Return 2-digit countr code for the given country'''
    for code, name in COUNTRIES.items():
        if name == country_name:
            return code
    return None


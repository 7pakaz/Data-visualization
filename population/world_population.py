import json
from country_codes import get_country_code
from pygal_maps_world.maps import World
from pygal.style import RotateStyle, LightColorizedStyle

#load the data into a list

filename = r'population\population_data.json'

#load data
with open(filename) as f:
    pop_data = json.load(f)

# Print the 2010 population for each country.
code_population = {}
for data in pop_data:
    if data['Year'] == '2010':
        country_name = data['Country Name']
        population = int(float(data['Value']))
        code = get_country_code(country_name)
        if code:
            code_population[code] = population

#group the countries into 3 population levels

cc_pops_1, cc_pops_2, cc_pops_3 = {},{},{}

for code, pops in code_population.items():
    if pops <= 10000000:
        cc_pops_1[code] = pops
    elif 10000000 < pops and pops <= 1000000000:
        cc_pops_2[code] = pops
    else:
        cc_pops_3[code] = pops


wm_style = RotateStyle("#336699",  base_style=LightColorizedStyle)
wm = World(style = wm_style)
wm.title = 'World Population in 2010, by Country'

wm.add('< 10M',cc_pops_1)
wm.add('10M - 1B',cc_pops_2)
wm.add('1B <',cc_pops_3)
wm.render_to_file('Population_World.svg')

import pygal
from pygal_maps_world.maps import World

wm = World()
wm.title = 'Population of Countries in India'
wm.add('India',{'in': 34126000})

wm.render_to_file('indiaaa.svg')
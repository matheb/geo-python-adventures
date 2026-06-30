'''
Below, we have given you the coordinates of 34 weather stations.
The location of a single station is determined with a pair of latitude and longitude coordinates.
 coordinates of all the stations are separated into two lists (lat and lon) and the names of the stations are in the stations list.
 From these lists, you would get, for example, the location of the first station by combining the latitude and longitude coordinates from the coordinate lists,
 and the name of that station from the stations list at index 0.

 Problem statement
In this problem your task is to print the names of weather stations located in the different zones.
Optionally, you can also report the percentage of weather stations that are allocated to each zone, which could be used to evaluate whether
certain zones were over/under-represented 70 years ago. This optional task does not affect your score on this problem.
'''

# Station names
stations = ['Hanko Russarö', 'Heinola Asemantaus', 'Helsinki Kaisaniemi',
            'Helsinki Malmi airfield', 'Hyvinkää Hyvinkäänkylä', 'Joutsa Savenaho',
            'Juuka Niemelä', 'Jyväskylä airport', 'Kaarina Yltöinen', 'Kauhava airfield',
            'Kemi Kemi-Tornio airport', 'Kotka Rankki', 'Kouvola Anjala',
            'Kouvola Utti airport', 'Kuopio Maaninka', 'Kuusamo airport',
            'Lieksa Lampela', 'Mustasaari Valassaaret', 'Parainen Utö', 'Pori airport',
            'Rovaniemi Apukka', 'Salo Kärkkä', 'Savonlinna Punkaharju Laukansaari',
            'Seinäjoki Pelmaa', 'Siikajoki Ruukki', 'Siilinjärvi Kuopio airport',
            'Tohmajärvi Kemie', 'Utsjoki Nuorgam', 'Vaala Pelso', 'Vaasa airport',
            'Vesanto Sonkari', 'Vieremä Kaarakkala', 'Vihti Maasoja', 'Ylitornio Meltosjärvi']

# Latitude coordinates of Weather stations
lats = [59.77, 61.2, 60.18, 60.25, 60.6, 61.88, 63.23, 62.4,
       60.39, 63.12, 65.78, 60.38, 60.7, 60.9, 63.14, 65.99,
       63.32, 63.44, 59.78, 61.47, 66.58, 60.37, 61.8, 62.94,
       64.68, 63.01, 62.24, 70.08, 64.501, 63.06, 62.92, 63.84,
       60.42, 66.53]

# Longitude coordinates of Weather stations
lons = [22.95, 26.05, 24.94, 25.05, 24.8, 26.09, 29.23, 25.67,
       22.55, 23.04, 24.58, 26.96, 26.81, 26.95, 27.31, 29.23,
       30.05, 21.07, 21.37, 21.79, 26.01, 23.11, 29.32, 22.49,
       25.09, 27.8, 30.35, 27.9, 26.42, 21.75, 26.42, 27.22,
       24.4, 24.65]

# Cutoff values that correspond to the centroid of Finnish mainland
# North - South
north_south_cutoff = 64.5

# East-West
east_west_cutoff = 26.3


# The lists for separating the stations by zones

north_west = []
north_east = []
south_west = []
south_east = []

print(north_west, south_west)

# the number of all stations

n = len(stations)

print(f"In the dataset there are {n} stations.")

index = 0
for station in stations:
    if lats[index] >= north_south_cutoff and lons[index] >= east_west_cutoff:
        north_east.append(station)
    elif lats[index] >= north_south_cutoff and lons[index] < east_west_cutoff:
        north_west.append(station)
    elif lats[index] < north_south_cutoff and lons[index] >= east_west_cutoff:
        south_east.append(station)
    elif lats[index] < north_south_cutoff and lons[index] < east_west_cutoff:
        south_west.append(station)
    index += 1


print(f"Number of Northwest stations: {len(north_west)}. \nThe names of the Northwest stations are:\n{north_west}")
print(f"Number of Northeast stations: {len(north_east)}. \nThe names of the Northeast stations are:\n{north_east}")
print(f"Number of Southwest stations: {len(south_west)}. \nThe names of the Southwest stations are:\n{south_west}")
print(f"Number of Southeast stations: {len(south_east)}. \nThe names of the Southeast stations are:\n{south_east}")

def share_percent(zone):
    return (len(zone) * 100) / n


north_west_share = share_percent(north_west)
north_east_share = share_percent(north_east)
south_west_share = share_percent(south_west)
south_east_share = share_percent(south_east)

print(f"Northwest contains {north_west_share:.0f}% of all stations.")
print(f"Northeast contains {north_east_share:.0f}% of all stations.")
print(f"Southwest contains {south_west_share:.0f}% of all stations.")
print(f"Southeast contains {south_east_share:.0f}% of all stations.")
import pandas as pd

kumpula = pd.read_csv("Kumpula_temps_May_Aug_2017.csv", na_values=['*', '**', '***', '****', '*****', '******'])
rovaniemi = pd.read_csv("Rovaniemi_temps_May_Aug_2017.csv", na_values=['*', '**', '***', '****', '*****', '******'])

kumpula_head = kumpula.head(1)
rovaniemi_head = rovaniemi.head(1)

print("HEAD===========")
print(kumpula_head)
print(rovaniemi_head)



"""
Part 2 (1 points)
Next you can find the median temperatures for the period the data covers.

What was the median Celsius temperature during the observed period in:
Helsinki Kumpula? (store the answer in a variable kumpula_median)
Rovaniemi? (store the answer in a variable rovaniemi_median)
"""

kumpula_median = kumpula["Celsius"].median()
rovaniemi_median = rovaniemi["Celsius"].median()

# YOUR CODE HERE

# Prints the median temperatures
print(f"Kumpula median: {kumpula_median}")
print(f"Rovaniemi median: {rovaniemi_median}")

"""
Part 3 (2 points)
The median temperatures above consider data from the entire summer (May-Aug), hence the differences might not be so clear.
Let's now find the mean temperatures from May and June 2017 in Kumpula and Rovaniemi.

From the kumpula and rovaniemi DataFrames, select the rows where values of the YR--MODAHRMN column are from May 2017
Assign these selected rows to the variables kumpula_may and rovaniemi_may (you can check the hints for help!)
Repeat the procedure for the month of June and assign those values to variables to kumpula_june and rovaniemi_june
"""

# Select the subset of the Kumpula and Rovaniemi data for the 5th and 6th month
kumpula_may = kumpula.loc[(201705010000 < kumpula["YR--MODAHRMN"]) & (kumpula["YR--MODAHRMN"] < 201705320000)]
rovaniemi_may = rovaniemi.loc[(201705010000 < rovaniemi["YR--MODAHRMN"]) & (rovaniemi["YR--MODAHRMN"] < 201705320000)]

kumpula_june = kumpula.loc[(201706010000 < kumpula["YR--MODAHRMN"]) & (kumpula["YR--MODAHRMN"] < 201706310000)]
rovaniemi_june = rovaniemi.loc[(201706010000 < rovaniemi["YR--MODAHRMN"]) & (rovaniemi["YR--MODAHRMN"] < 201706310000)]

# # YOUR CODE HERE
# raise NotImplementedError()
# Check that the subsets look ok:

print(f"First values in May, Kumpula:\n{kumpula_may.head()}\n")
print(f"Last values in May, Kumpula:\n{kumpula_may.tail()}")
print(f"First values in June, Kumpula:\n{kumpula_june.head()}\n")
print(f"Last values in June, Kumpula:\n{kumpula_june.tail()}")
print(f"First values in May, Rovaniemi:\n{rovaniemi_may.head()}\n")
print(f"Last values in May, Rovaniemi:\n{rovaniemi_may.tail()}")
print(f"First values in June, Rovaniemi:\n{rovaniemi_june.head()}\n")
print(f"Last values in June, Rovaniemi:\n{rovaniemi_june.tail()}")


"""
Part 4 (1 point)
Now you can make your temperature data from both locations and months easier to compare by printing out a few useful values.

Use the print() function to show the mean, min and max Celsius temperatures for both places in May and June using the new subset dataframes (kumpula_may, rovaniemi_may, kumpula_june, and rovaniemi_june).
"""

print(f"MAY, Kumpula:\nmin: {kumpula_may['Celsius'].min()} max: {kumpula_may['Celsius'].max()} mean: {kumpula_may['Celsius'].mean().round(0)}\ntemperatures in Celsius")
print(f"MAY, Rovaniemi:\nmin: {rovaniemi_may['Celsius'].min()} max: {rovaniemi_may['Celsius'].max()} mean: {rovaniemi_may['Celsius'].mean().round(0)}\ntemperatures in Celsius")

print(f"JUNE, Kumpula:\nmin: {kumpula_june['Celsius'].min()} max: {kumpula_june['Celsius'].max()} mean: {kumpula_june['Celsius'].mean().round(0)}\ntemperatures in Celsius")
print(f"JUNE, Rovaniemi:\nmin: {rovaniemi_june['Celsius'].min()} max: {rovaniemi_june['Celsius'].max()} mean: {rovaniemi_june['Celsius'].mean().round(0)}\ntemperatures in Celsius")
import pandas as pd

data = pd.read_csv("6153237444115dat.csv", na_values=['*', '**', '***', '****', '*****', '******'])

head = data.head(1)

print("HEAD===========")
print(head)


print("ROWS============")
print(data.shape[0])

"""
Part 2 (1 point)
Next, your task is to subset the data and remove rows with missing temperature values.

Select the columns USAF, YR--MODAHRMN, TEMP, MAX, and MIN from the data dataframe and assign them to the variable selected
Remove all rows from selected that have NoData in the column TEMP using the dropna() function
"""


selected = data[["USAF", "YR--MODAHRMN", "TEMP", "MAX", "MIN"]].dropna()

print(f"selected = {selected}")
selected.head()

#Check how many rows you have after removing the no-data values:

len(selected)
print(f"len(selected) = {len(selected)}")

"""
Part 3 (1 point)
Next, you can convert the temperature values in Fahrenheit to Celsius.

Create a new column in selected called Celsius
Convert the Fahrenheit temperatures from TEMP using the conversion formula below and store the results in the new Celsius column.
 

Round the values in the Celsius column to have 0 decimals (do not create a new column, update the current one)
Convert the Celsius values into integers (do not create a new column, update the current one)
"""


def fahr_to_celsius(temp_fahrenheit):
    return (temp_fahrenheit - 32) / 1.8


selected["Celsius"] = 0
selected["Celsius"] = fahr_to_celsius(selected["TEMP"]).round(0).astype(int)

print('selected')
print(selected)


"""
Part 4 (1 point)
Your next task is to divide selected into two separate dataframes. Please use the given variable names and write your answer in the code cell below.

Select all rows from the selected DataFrame with the USAF code 29980 and store them in a variable called kumpula
Select all rows from the selected DataFrame with the USAF code 28450 and store them in a variable called rovaniemi
"""

kumpula = selected.loc[selected["USAF"].isin([29980])]
rovaniemi = selected.loc[selected["USAF"].isin([28450])]

# Check the dataframe
print(f"Kumpula: \n{kumpula.head()}\n")
# Check the dataframe
print(f"Rovaniemi: \n{rovaniemi.head()}\n")


"""
Part 5 (1 point)
Now you can save your selections to csv files.

Save the kumpula DataFrame in the file Kumpula_temps_May_Aug_2017.csv (CSV format)
Save the rovaniemi DataFrame in the file Rovaniemi_temps_May_Aug_2017.csv (CSV format)
For each file, be sure to

Separate the columns with commas (,)
Use only 2 decimals for the floating point numbers
"""

kumpula.to_csv('Kumpula_temps_May_Aug_2017.csv', sep=",", float_format="%.2f")
rovaniemi.to_csv('Rovaniemi_temps_May_Aug_2017.csv', sep=",", float_format="%.2f")
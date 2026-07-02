"""
Problem 1 - Reading in a tricky data file (2 points)
You first task for this exercise is to read in the data file data/1091402.txt to a variable called data. Pay attention to the input data structure and no data values.

Scores for this problem
Your score on this problem will be based on following criteria:

Reading the data into a variable called data using pandas
Skipping the second row of the datafile that contains ---------- characters that don't belong to the data
Convert the no-data values (-9999) into NaN
Calculating basic statistics from the data
Including comments that explain what most lines in the code do
"""

import pandas as pd

data = pd.read_table("1091402.txt", sep=r"\s+", skiprows=[1], na_values=[-9999, '-9999'])

# Check that the dataframe looks ok:
head = data.head(100)
print(head)
print(len(head))

# head.to_csv('data_test.csv', sep=",", float_format="%.2f")


""""
Part 2 (1 point)
In this section, you will calculate some basic statistics of the input data.

Calculate how many no-data (NaN) values there are in the TAVG column
Assign your answer to a variable called tavg_nodata_count
"""

tavg_nodata_count = data["TAVG"].isna().sum()


# Print out the solution:
print(f'Number of no-data values in column "TAVG": {tavg_nodata_count}')


"""
Calculate how many no-data (NaN) values there are for the TMIN column
Assign your answer into a variable called tmin_nodata_count
"""

tmin_nodata_count =  data["TMIN"].isna().sum()

# Print out the solution:
print(f'Number of no-data values in column "TMIN": {tmin_nodata_count}')


"""
Calculate the total number of days covered by this data file
Assign your answer into a variable called day_count
day_count = None
"""

day_count = data["DATE"].nunique()

# Print out the solution:
print(f'Number of days: {day_count}')


"""Find the date of the oldest (first) observation
Assign your answer into a variable called first_obs
"""

first_obs = data["DATE"].min()

# Print out the solution:
print(f'Date of the first observation: {first_obs}')


"""Find the date of the most recent (last) observation
Assign your answer into a variable called last_obs
"""

# YOUR CODE HERE
last_obs = data["DATE"].max()
# Print out the solution:
print(f'Date of the last observation: {last_obs}')


"""Find the average temperature for the whole data file (all observtions) from column TAVG
Assign your answer into a variable called avg_temp"""

avg_temp = data["TAVG"].mean()

# Print out the solution:
print(f'Average temperature (F) for the whole dataset: {round(avg_temp, 2)}')


"""
Find the average TMAX temperature over the Summer of '69 (months May, June, July, and August of the year 1969)
Assign your answer into a variable called avg_temp_1969
"""

avg_temp_1969 = data.loc[(data["DATE"] > 19690430) & (data["DATE"] < 19690901)]["TAVG"].mean()


# This test print should print a number
print(f"Average temperature (F) for the Summer of '69: {round(avg_temp_1969, 2)}")


"""
Problem 2 - Calculating monthly average temperatures (3 points)
For this problem your goal is to calculate monthly average temperatures in degrees Celsius from the daily Fahrenheit values we have in the data file. You can continue working with the same DataFrame that you used in Problem 1.

Scores for this problem
Your score on this problem will be based on following criteria:

Calculating the monthly average temperatures in degrees Celsius for the each month in the dataset (i.e., for each month of each year)
You should store the monthly average temperatures in a new Pandas DataFrame called monthly_data
monthly_data should contain a new column called temp_celsius the monthly average temperatures in Celsius
Convert the TAVG values in Fahrenheit into Celsius and store the output in the temp_celsius
Including comments that explain what most lines in the code do
"""

def fahr_to_celsius(temp_fahrenheit):
    return (temp_fahrenheit - 32) / 1.8

data["YEAR_MONTH"] = data["DATE"].astype(str).str[:6]
data["month"] = data["DATE"].astype(str).str[4:6]

data.dropna(subset="TAVG", inplace=True)

data["Celsius"] = fahr_to_celsius(data["TAVG"]).round(0).astype(int)

print(data.head())

grouped_by_month = data.groupby('YEAR_MONTH')


# Create the new DataFrame for the aggregated values ---------------------------------------------------------
monthly_data = pd.DataFrame()

# Iterate over the groups

for key, group in grouped_by_month:
    # Calculate the aggregated mean

    temp_celsius = group["Celsius"].mean()


    # Prepare a row with the newly calculate data
    row = pd.DataFrame([[key, temp_celsius, key[4:]]],
                       columns=['YEAR_MONTH', 'temp_celsius', 'month'])

    # Concatenate the aggregated values into the monthly_data DataFrame
    monthly_data = pd.concat([monthly_data, row], ignore_index=True)

print("MOnthly data======")
print(monthly_data)



# This test prints the length of variable monthly_data
print(len(monthly_data))
# This test prints the column names of monthly_data
print(monthly_data.columns.values)
# This test prints the mean of temp_celsius
print(monthly_data['temp_celsius'].mean())
# This test prints the median of temp_celsius
print(round(monthly_data['temp_celsius'].median(), 2))



""""
Problem 3 - Calculating temperature anomalies (5 points)
Our goal in this problem is to calculate monthly temperature anomalies in order to see how temperatures have changed over time, relative to an observation period between 1952-1980. 
You can continue working with the same data that you used in Problems 1 and 2.

Your score on this problem will be based on following criteria:

Part 1
Calculating the average (mean) temperature for each month (e.g., January, February, March, ...) over the period from 1952 up to and including 1980 in a new DataFrame called reference_temps
You should end up with 12 values, 1 mean temperature for each month during the time period (see example table and figure below).
The columns in the new DataFrame should be month and ref_temp
Your reference_temps dataframe should have the following structure: 1 value for each month of the year (12 total) and the values represent and average in the observation period 1952-1980. 
The ref_temp temperatures should be in degrees Celsius.
"""

data["month"] = data["DATE"].astype(str).str[4:6]

print(f"data with month ------- {data}")


data_1952_1980 = data.loc[data["DATE"] < 19810000]


print(f"data_1952_1980 ------- {data_1952_1980}")

grouped_by_month = data.groupby('month')

def get_mean_temp_by_groups(groups, temp_to_mean, group_label, aggregated_value_label) :
    aggregated_data = pd.DataFrame()

    # Iterate over the groups
    for key, group in groups:
        # Calculate the aggregated mean temp
        mean_temp = group[temp_to_mean].mean()

        # Prepare a row with the newly calculate data
        row = pd.DataFrame([[key, mean_temp]],
                           columns=[group_label, aggregated_value_label])

        # Concatenate the aggregated values into the aggregated_data DataFrame
        aggregated_data = pd.concat([aggregated_data, row], ignore_index=True)

    return aggregated_data



reference_temps = get_mean_temp_by_groups(grouped_by_month, "Celsius", "month", "ref_temp")

print(f"reference_temps?????   {reference_temps}")


"""
Part 2
Calculating a temperature anomaly for every month in the monthly_data DataFrame using the corresponding monthly average temperature for each of the 12 months:
In order to achieve this you need to make a table join (see hints for this week) between monthly_data and ref_temps based on the month.
The temperature anomaly is calculated as the difference between the temperature for a given month (temp_celsius column in monthly_data) and the corresponding monthly reference temperature (ref_temp column inreference_temps).
Store the result in a new column "diff"
As the output of the table join and the calculation, you should have three new columns in the monthly_data DataFrame:

diff: The temperature anomaly, i.e. the difference between the temperature for a given month (e.g., February 1960) and the mean temperature during the reference period (e.g., the average of all Februaries between 1952 and 1980),
month: The month for that row of observations
ref_temp: The monthly reference temperature
A summary of the relationships between the monthly_data and reference_temps DataFrames, as well as how the diff value should be calculated in the monthly_data DataFrame is presented in the figure below.
"""


print(f"frist====== {monthly_data}")
print(f"second====== {reference_temps}")


joined_reference_temp = monthly_data.merge(reference_temps, on='month', how='outer')

print(f"joined_reference_temp///////:")
print(joined_reference_temp)

joined_reference_temp["diff"] = joined_reference_temp["temp_celsius"] - joined_reference_temp["ref_temp"]

print(f"joined_reference_temp:")
print(joined_reference_temp)


# You should finally report which month had the greatest weather anomaly during the observed time period.
min = joined_reference_temp["diff"].min()
max = joined_reference_temp["diff"].max()

print(f"Min and Max difference: {min} {max}")

#The absolute valule of min is greater than the max, so we search the month with the mind difference

greatest_anomaly = joined_reference_temp.loc[joined_reference_temp["diff"].isin([min])]["month"]

print(f"greatest_anomaly in: {greatest_anomaly}")


# Check the joined monthly data:
joined_reference_temp.head()
# Print out desriptive statistics for the relevant columns:
joined_reference_temp[["temp_celsius", "ref_temp", "diff"]].describe()
import pandas as pd

"""
Problem 4 (optional) - Parsing daily temperatures
This is an optional task for those who want more practice.

This problem is more challenging as we provide only minimal instructions for completing the given tasks. You will need to search through the pandas documentation (and other resources) for help. We will cover data aggregation in more detail during Lesson 6, so this is a good opportunity to get a head start for next week!

In this problem, the aim is to aggregate the hourly temperature data for Helsinki Kumpula and Rovaniemi weather stations to the daily level. Currently, there are (at most) 3 measurements per hour in the data as you can see from the YR--MODAHRMN column (Year-Month-Day-Hour-Minute in Greenwich Mean Time (GMT):

    USAF  YR--MODAHRMN  TEMP  MAX  MIN  Celsius
0  28450  201705010000  31.0  NaN  NaN       -1
1  28450  201705010020  30.0  NaN  NaN       -1
2  28450  201705010050  30.0  NaN  NaN       -1
3  28450  201705010100  31.0  NaN  NaN       -1
4  28450  201705010120  30.0  NaN  NaN       -1
The output should contain mean, max, and min Celsius temperatures for each day (for example, one mean temperature value for the 1st of May and so on).

What to do
Your task is to summarize the information for each day by aggregating (grouping) the DataFrame.
The output should be a new DataFrame where you have calculated the mean, max, and min Celsius temperatures for each day separately based on hourly values.
Repeat the task for the two data sets you created in Problem 2 (May-August temperatures from Rovaniemi and Kumpula).

"""

# Prepare Kumpula and Rovaniemi dataframes from scratch

data = pd.read_csv("6153237444115dat.csv", na_values=['*', '**', '***', '****', '*****', '******'])
selected = data[["USAF", "YR--MODAHRMN", "TEMP"]].dropna()

print(f"selected = {selected}")
selected.head()

# Check how many rows you have after removing the no-data values:

len(selected)
print(f"len(selected) = {len(selected)}")


# Prepare the Celsius column


def fahr_to_celsius(temp_fahrenheit):
    return (temp_fahrenheit - 32) / 1.8


selected["Celsius"] = 0
selected["Celsius"] = fahr_to_celsius(selected["TEMP"]).round(0).astype(int)

print('selected')
print(selected)


# Select the data for the 2 cities

kumpula = selected.loc[selected["USAF"].isin([29980])]
rovaniemi = selected.loc[selected["USAF"].isin([28450])]


# Prepare getter function for converting the datum integer to actual dates for grouping and better readabality

def getYear(date_int):
    return date_int.astype(str).str[:4]


def getMonth(date_int):
    return date_int.astype(str).str[4:6]


def getDay(date_int):
    return date_int.astype(str).str[6:8]


kumpula['Year'] = getYear(kumpula['YR--MODAHRMN'])
kumpula['Month'] = getMonth(kumpula['YR--MODAHRMN'])
kumpula['Day'] = getDay(kumpula['YR--MODAHRMN'])

kumpula["MONTH_DAY"] = kumpula["Month"].str.zfill(2) + "-" + kumpula["Day"].str.zfill(2)

print(f"kumpula: {kumpula}")

# Group the data by the days
kumpula_grouped_by_day = kumpula.groupby('MONTH_DAY')

print(f"Kumpula grouped: {kumpula_grouped_by_day}, len: {len(kumpula_grouped_by_day)}")

keys = list(kumpula_grouped_by_day.groups.keys())
key = keys[0]

print(f"kumpula_grouped_by_day.groups.keys(): {keys}")
print(f"kumpula_grouped_by_day key: {key}")

kumpula_grouped = kumpula_grouped_by_day.get_group(key)

print(f"Kumpula grouped====: {kumpula_grouped}")


# Create the new DataFrame for the aggregated values ---------------------------------------------------------
kumpula_daily_data = pd.DataFrame()

# Iterate over the groups

for key, group in kumpula_grouped_by_day:
    # Calculate the aggregated mean, min and max temperatures
    kumpula_mean_by_day = group["Celsius"].mean()
    kumpula_max_by_day = group["Celsius"].max()
    kumpula_min_by_day = group["Celsius"].min()

    # Prepare a row with the newly calculate data
    row = pd.DataFrame([[key, kumpula_min_by_day, kumpula_max_by_day, kumpula_mean_by_day]],
                       columns=['MONTH_DAY', 'MEAN', 'MAX', 'MEAN'])

    # Concatenate the aggregated values into the kumpula_daily_data DataFrame
    kumpula_daily_data = pd.concat([kumpula_daily_data, row], ignore_index=True)

print(kumpula_daily_data)

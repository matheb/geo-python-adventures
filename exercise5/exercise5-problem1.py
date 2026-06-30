import pandas as pd

data = pd.read_csv("6153237444115dat.csv", na_values=['*', '**', '***', '****', '*****', '******'])


head = data.head()

print("HEAD===========")
print(head)

tail = data.tail()

print("TAIL============")
print(tail)

"""
Part 2 (0.5 points)
In the cell below, fill in the variables values to print answers to these questions:

How many rows is there in the data (variable rows)?
What are the column names (variable column_names)?
What are the datatypes of the columns (variable column_datatypes)?
"""


row_count = len(data)
column_names = data.columns.values
column_datatypes = data.dtypes

# Print the number of rows in the dataframe:
print(f"There are {row_count} rows")
# Print the column names:
print(f"The columns are: \n{column_names}")
# Print the column datatypes:
print(f"The column types are: \n{column_datatypes}")


"""
Part 3 (1 point)
In the cell below, fill in the variables values to print answers to these questions:

What is the mean Fahrenheit temperature in the data (temp_mean variable calculated from the TEMP column)?
What is the standard deviation of the maximum temperature (temp_max_std variable calculated from the MAX column)?
How many unique stations exists in the data (station_count variable calcualted from the USAF column)?
"""


# Calculate mean temperature
temp = data["TEMP"]
print(f" temp:  \n{temp}")

temp_max = data["TEMP"].max()

print(f"temp_max: {temp_max}")
print(f" type of temp_max: {type(temp_max)}")
print(f" shape of temp_max: {temp_max.shape}")
temp_mean = temp_max+data["TEMP"].mean()

# Calculate standard deviaton of the maximum temperature:
temp_max_std = temp_max - temp_mean

#Calculate number of unique stations:
station_count = data["USAF"].nunique()


# Check mean temperature value
print(f"The mean temperature in Fahrenheit is {round(temp_mean,1)}")
# Check standard deviation value
print(f"The standard deviation of maximum temperature is {round(temp_max_std, 1)}")
# Check number of stations value
print(f"The number of unique stations is {station_count}")
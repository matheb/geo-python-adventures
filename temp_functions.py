"""
Problem 3 - Applying the classifier

Finally, we can bring together the pieces that we have created in problems 1 and 2.
Here, your aim is to take advantage of your new functions and sort a dataset of temperatures in Fahrenheit into four different classes.

"""

from exercise4 import fahr_to_celsius
from exercise4_problem2 import temp_classifier

# List of half-hourly temperature values (in degrees Fahrenheit) for one week
temp_data =  [19, 21, 21, 21, 23, 23, 23, 21, 19, 21, 19, 21, 23, 27, 27, 28, 30, 30, 32, 32, 32, 32,
              34, 34, 34, 36, 36, 36, 36, 36, 36, 34, 34, 34, 34, 34, 34, 32, 30, 30, 30, 28, 28, 27,
              27, 27, 23, 23, 21, 21, 21, 19, 19, 19, 18, 18, 21, 27, 28, 30, 32, 34, 36, 37, 37, 37,
              39, 39, 39, 39, 39, 39, 41, 41, 41, 41, 41, 39, 39, 37, 37, 36, 36, 34, 34, 32, 30, 30,
              28, 27, 27, 25, 23, 23, 21, 21, 19, 19, 19, 18, 18, 18, 21, 25, 27, 28, 34, 34, 41, 37,
              37, 39, 39, 39, 39, 41, 41, 39, 39, 39, 39, 39, 41, 39, 39, 39, 37, 36, 34, 32, 28, 28,
              27, 25, 25, 25, 23, 23, 23, 23, 21, 21, 21, 21, 19, 21, 19, 21, 21, 19, 21, 27, 28, 32,
              36, 36, 37, 39, 39, 39, 39, 39, 41, 41, 41, 41, 41, 41, 41, 41, 41, 39, 37, 36, 36, 34,
              32, 30, 28, 28, 27, 27, 25, 25, 23, 23, 23, 21, 21, 21, 19, 19, 19, 19, 19, 19, 21, 23,
              23, 23, 25, 27, 30, 36, 37, 37, 39, 39, 41, 41, 41, 39, 39, 41, 43, 43, 43, 43, 43, 43,
              43, 43, 43, 39, 37, 37, 37, 36, 36, 36, 36, 34, 32, 32, 32, 32, 30, 30, 28, 28, 28, 27,
              27, 27, 27, 25, 27, 27, 27, 28, 28, 28, 30, 32, 32, 32, 34, 34, 36, 36, 36, 37, 37, 37,
              37, 37, 37, 37, 37, 37, 36, 34, 30, 30, 27, 27, 25, 25, 23, 21, 21, 21, 21, 19, 19, 19,
              19, 19, 18, 18, 18, 18, 18, 19, 23, 27, 30, 32, 32, 32, 32, 32, 32, 34, 34, 34, 34, 34,
              36, 36, 36, 36, 36, 32, 32, 32, 32, 32, 32, 32, 32, 30, 30, 30, 30, 30, 30, 30, 30, 30,
              30, 30, 30, 30, 28, 28]

print(f"LENGTH of temp_data = {len(temp_data)}")

# Create an empty list called temp_classes (which will be filled with temperature class numbers later)

temp_classes = []

"""
Convert the Fahrenheit temperatures in the temp_data list into Celsius and classify the Celsius temperatures using the importend functions. The output should be stored in the temp_classes list.

You can do the temperature conversion and classification inside one for loop:

Iterate over the list of Fahrenheit temperatures (i.e., create a for loop), and inside the loop:

Create a new variable called temp_celsius in which you assign the temperature in Celsius using the fahr_to_celsius function to convert the Fahrenheit temperature into Celsius
Create a new variable called temp_class in which you assign the temperature class number (0, 1, 2, or 3) using the temp_classifier function
Add the temp_class value to the temp_classes list"""

for temp in temp_data:
    temp_celsius = fahr_to_celsius(temp)
    temp_class = temp_classifier(temp_celsius)
    temp_classes.append(temp_class)

zeros = temp_classes.count(0)
ones = temp_classes.count(1)
twos = temp_classes.count(2)
threes = temp_classes.count(3)


# 1. How many 0 values exist in the temp_classes list?
print("1. How many 0 values exist in the temp_classes list?")
print(temp_classes.count(0))

# 2. How many 1 values exist in the temp_classes list?
print("2. How many 1 values exist in the temp_classes list?")
print(temp_classes.count(1))

# 3. How many 2 values exist in the temp_classes list?
print("3. How many 2 values exist in the temp_classes list?")
print(temp_classes.count(2))

# 4. How many 3 values exist in the temp_classes list?
print("4. How many 3 values exist in the temp_classes list?")
print(temp_classes.count(3))

print(f"Length of list: {len(temp_classes)}")


import inspect

# Check that functions are in the namespace
assert inspect.isfunction(fahr_to_celsius)
assert inspect.isfunction(temp_classifier)
# Check that variable has been created
assert 'temp_celsius' in locals()
assert 'temp_class' in locals()
assert 'temp_classes' in locals()

# Check that temp_classes is a list
assert type(temp_classes) == list
# Check that the functions have a single parameter
t_params = list(inspect.signature(temp_classifier).parameters.keys())
f_params = list(inspect.signature(fahr_to_celsius).parameters.keys())
assert len(t_params) == 1
assert len(f_params) == 1
#Check that required variables exists and print their value (check manually that the answers make sense!):

# Check the variable "zeros"
assert 'zeros' in locals()
print(zeros)
# Check the variable "ones"
assert 'ones' in locals()
print(ones)
# Checkthe variable "twos"
assert 'twos' in locals()
print(twos)
# Check the variable "threes"
assert 'threes' in locals()
print(threes)

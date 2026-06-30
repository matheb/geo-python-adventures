"""
Problem 1 - Simple temperature calculator

In the first problem your aim is to create a function that converts the input temperature from degrees Fahrenheit to degrees Celsius.
The conversion formula from Fahrenheit to Celsius can be found below.

T_Celsius =  (T_Fahrenheit - 32) / 1.8

If everything in your script is working properly the following test case should work:

`>>> print(f"32 degrees Fahrenheit is equal to {fahr_to_celsius(32)} degrees Celsius.")
32 degrees Fahrenheit is equal to 0.0 degrees Celsius.`


"""


# Create a function in the cell below to convert temperatures from Fahrenheit to Celsius.

"""
The function should be called fahr_to_celsius
It should have one parameter called temp_fahrenheit
It should return a single value, the converted temperature
You should include some inline comments and a docstring
"""

def fahr_to_celsius(temp_fahrenheit):
    return (temp_fahrenheit - 32) / 1.8

# 1. What is 48° Fahrenheit in Celsius?
print("What is 48° Fahrenheit in Celsius? ")
print(fahr_to_celsius(48))

# 2. What about 71° Fahrenheit in Celsius?
print("What about 71° Fahrenheit in Celsius?")
print(fahr_to_celsius(71))

import inspect

# Check that function exists
assert inspect.isfunction(fahr_to_celsius), 'Fahr_to_celsius should be a function.'

# Check that the function has a single parameter and the parameter name is correct
params = list(inspect.signature(fahr_to_celsius).parameters.keys())
assert len(params) == 1, 'The function should have one parameter'
assert params[0] == 'temp_fahrenheit', 'The parameter name should be "temp_fahrenheit".'

# Check that the function produces correct answers for:
# 1. What is 48° Fahrenheit in Celsius?
assert round(fahr_to_celsius(48), 2) == 8.89

# 2. What about 71° Fahrenheit in Celsius?
assert round(fahr_to_celsius(71), 2) == 21.67
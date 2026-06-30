"""
Problem 2 - Temperature classifier

In Problem 2 of Exercise 3 last week we practiced how to classify temperatures into four different classes: cold, slippery, comfortable, and warm.
Let's continue working with the same idea.
Here, you should create a function called temp_classifier that accepts a temperature value in Celsius that will be reclassified into integer numbers 0-3 based on following criteria:

Return value	Classification criteria
0	Temperatures below -2 degrees Celsius
1	Temperatures equal or warmer than -2, but less than +2 degrees Celsius
2	Temperatures equal or warmer than +2, but less than +15 degrees Celsius
3	Temperatures equal or warmer than +15 degrees Celsius
"""

"""
Create a function in the cell below to classify temperatures as directed.

Your function should be called temp_classifier
It should have a single parameter called temp_celsius
It should properly classify temperatures for a given temperature input value
"""

def temp_classifier(temp_celsius):
    if temp_celsius < - 2:
        return 0
    elif temp_celsius >= -2 and temp_celsius < 2:
        return 1
    elif temp_celsius >= 2 and temp_celsius < 15:
        return 2
    else :
        return 3


# 1. What is the class value for 16.5 degrees Celsius?
print("What is the class value for 16.5 degrees Celsius?")
print(temp_classifier(16.5))

# 2. What is the class value for +2 degrees Celsius?
print("What is the class value for +2 degrees Celsius?")
print(temp_classifier(2))

import inspect

# Check that function exists
assert inspect.isfunction(temp_classifier)
# Check that the function has a single parameter and the pamameter name is correct
params = list(inspect.signature(temp_classifier).parameters.keys())
assert len(params) == 1
assert params[0] == 'temp_celsius'
#Check that the function produces correct answers for selected values:

# 1. What is the class value for 16.5 degrees (Celsius)?
assert temp_classifier(16.5) == 3, 'Wrong class'
print("ok :)")
# 2. What is the class value for +2 degrees (Celsius)?
assert temp_classifier(2) == 2, 'Wrong class'
print("ok :)")
# 3. What is the class value for +1 degrees (Celsius)?
assert temp_classifier(1) == 1, 'Wrong class'
print("ok :)")
# 4. What is the class value for -5 degrees (Celsius)?
assert temp_classifier(-5) == 0, 'Wrong class'
print("ok :)")
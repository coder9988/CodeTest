# 4. Write a program that:
#  a) Uses the map() function with a lambda to convert a list of temperatures in Celsius to Fahrenheit. Formula: F = (C × 9/5) + 32 
# b) Uses the filter() function with a lambda to keep only temperatures above 100°F from the result 
# c) Prints both results 

temp = [50,90,87,0]
ans1 = list(map(lambda x: x*(9/5)+32,temp))
ans2 = filter(lambda f: f>100,ans1)
print(list(ans1))
print(list(ans2))

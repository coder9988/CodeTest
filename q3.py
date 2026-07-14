# 3. Write a Python program to: 
#  Create a function that used *args to take monthly salary of any number of months -> calculate_tax(*salaries) 
#  This function calculates tax for each month (10% of salary). Use lambda and map() to calculate the tax and store the taxes into a list
#  Add all the taxes in the list and return the total tax from the function 
#  Use exception handling while calculating tax to ensure valid numeric salary entries. 
# o Handle TypeError 
#  Handle all other errors 



def calculate_tax(*salaries):
      # ans = list(salaries)
  try:
    ans = list(map(lambda x: x*0.10,salaries))
    return ans
  except TypeError:
    print("Values must be numeric")
  except Exception as e:
    print(e)
ans = calculate_tax(50,150)
print(ans)
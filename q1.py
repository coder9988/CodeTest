# Using list comprehension, create a list of all numbers from 1 to 50 that are divisible by 3. Print the list and also print its length.

l = [i for i in range(1,50) if i%3==0]
print("List:",l)
print("Length:",len(l))


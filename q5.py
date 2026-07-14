# 5. Write a generator function fibonacci(n) that yields the first n Fibonacci numbers. Use it with a for loop and also demonstrate using next() manually for the first 4 values. [10 marks] 

def gen(n):
  x = 0 
  y = 1
  z = 0
  for i in range(0,n):
    yield x
    z = x + y
    x = y
    y = z
ans = gen(5)
print(next(ans))
print(next(ans))
print(next(ans))
print(next(ans))
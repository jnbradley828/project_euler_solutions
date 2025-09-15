import math

n = 100
n_fac = math.factorial(n)

addends = [int(digit) for digit in str(n_fac)]
sum = sum(addends)
print(sum)
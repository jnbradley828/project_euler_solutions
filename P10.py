#Find sum of all primes below 2 million.

import math
def isPrime(x): #write a function that tests if a number is prime
    if x == 2:
        return True
    else:
        for int in range(2, math.ceil(math.sqrt(x))+1):
            if x % int == 0:
                return False
        return True

sum = 0
for x in range(2,2000000):
    if isPrime(x) is True:
        sum = sum + x

print(sum)
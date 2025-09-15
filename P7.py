#What is the 10001st prime number (starting with 2)?

import math

nPrime = int(input('Enter a number: '))
n = 0
i = 2
lastPrime = None

def isPrime(x): #write a function that tests if a number is prime
    if x == 2:
        return True
    else:
        for int in range(2, math.ceil(math.sqrt(x))+1):
            if x % int == 0:
                return False
        return True

while n < nPrime:
    if isPrime(i) is True:
        lastPrime = i
        n = n + 1
    i = i + 1

print('The', str(nPrime) + 'nd prime number is', lastPrime)

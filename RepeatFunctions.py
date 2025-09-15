import math
import time

def isPrime(x): #write a function that tests if a number is prime
    if x == 2:
        return True
    elif x == 1:
        return False
    else:
        for int in range(2, math.isqrt(x)+1):
            if x % int == 0:
                return False
        return True
def primesBelow(n: int):
    if n <= 2:
        return []

    isPrime = [True] * n
    isPrime[0] = isPrime[1] = False

    for prime in range(2, math.isqrt(n)+1):
        for i in range(prime**2, n, prime):
            isPrime[i] = False

    # Returns a tuple with a list of the primes, and the primes map.
    return ([index for index in range(n) if isPrime[index]], isPrime)

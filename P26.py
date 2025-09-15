#Find value of d < 1000 for which 1/d results in the longest recurring decimal cycle.
#Hint: If the denominator is divisible by 3 or 7, it will have a repeating decimal.

#Step 1: find if d is divisible by prime number other than 2 or 5.

def isPrime(x: int):
    result = True
    if x == 1:
       return False
    for i in range(2, int(x/2)+1):
        if x % i == 0 and x != i:
            result = False
            return result
        else:
            continue
    return result

import math
def findFactors(x: int):
    factors = []
    for i in range(1, math.ceil(x/2)):
        if x % i == 0 and i not in factors:
            factors.append(i)
            factors.append(x/i)
    return factors

def primeFactors(x: int):
    primeFacs = []
    for i in findFactors(x):
        if isPrime(i) is True:
            primeFacs.append(i)
    return primeFacs

def isRepeating(d: int):
    allPrimeFacs = primeFactors(d)
    relevantFacs = []
    for i in allPrimeFacs:
        if i != 2 and i != 5:
            relevantFacs.append(i)
    if len(relevantFacs) > 0:
        return True
    else:
        return False

#Step 2: Find the length of a repeating decimal.
def longDivOnce(numerator, denominator):
    newNum = int(numerator)
    newDen = int(denominator)
    if newNum // newDen == 0:
        newNum = 10 * newNum
    return newNum % newDen

def longDivTilRepeat(numerator, denominator):
    remainders = []
    thisRemainder = int(numerator)
    while remainders == [] or remainders[-1] not in remainders[:-1]:
        thisRemainder = longDivOnce(thisRemainder, denominator)
        remainders.append(thisRemainder)
    return remainders

def lenRepeating(numerator, denominator):
    if isRepeating(denominator) is True:
        return len(longDivTilRepeat(numerator, denominator)) -1
    else:
        return 0

maxLen = 0
maxLenDenom = None
for i in range(3,1000):
    if lenRepeating(1, i) > maxLen:
        maxLen = lenRepeating(1, i)
        maxLenDenom = i

print(maxLenDenom, maxLen)
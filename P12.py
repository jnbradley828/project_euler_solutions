## What is the first triangle number (number that is the sum of sequential natural numbers) to have over 500 divisors.

## Define function to check number of divisors.
import math
def numDiv(x):
    numDivs = 0
    if x == 1:
        numDivs = 1
    else:
        for int in range(1, math.ceil(math.sqrt(x))):
            if x % int == 0:
                numDivs += 2
        if x % math.sqrt(x) == 0:
            numDivs += 1
    return numDivs

## Iteratively generate triangular numbers until sum has over 500 divisors.
sum = 1
i = 2
while numDiv(sum) <= 500:
    sum += i
    i += 1

print(f'The sum of the first {i-1} numbers is {sum}, which has more than 500 divisors.')
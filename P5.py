#Find smallest positive number that is evenly divisible by all numbers from 1-20. Hint: 2520 is smallest number that can be divided by all numbers from 1-10.

import math
n = int(input('Enter a number: '))
guess = (math.factorial(n)/math.factorial(math.floor(n/2)))

def colDiv(x, n):   #function to text if number x is divisible by every integer from 1 to a number n.
    result = True
    for i in range(math.ceil(n/2), n+1):
        if x % i == 0:
            continue
        else:
            result = False
            break
    return result

int = 2
while int < math.sqrt(guess):   #keep dividing until it is no longer divisible by every number from (1,n)
    if guess % int == 0 and colDiv(guess/int, n) is True:
        guess = guess / int
    else:
        int = int + 1
print(guess, 'is the smallest number evenly divisible by every integer from 1 to', n)
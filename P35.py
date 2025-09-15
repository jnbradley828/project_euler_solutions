# First of all, we only need to test odd digits (we can include the number 2 without testing)
# Also, we can exclude numbers containing the digit 5.
# Second, if the sum of the digits is divisible by 3, we can skip because the number itself is divisble by 3

import math
import RepeatFunctions as rf

import time
timeA = time.time()

# oddNums = [((i*2)-1) for i in range(2,500_001) if len(str(i)) == 1 or '5' not in str(i)]
# # oddNums = []
# # for num in oddNums1:
# #     strNum = str(num)
# #     lenNum = len(strNum)
# #     if '5' not in strNum:
# #         oddNums.append(num)
# #     else:
# #         if lenNum == 1:
# #             oddNums.append(num)
#
# primesBelowMillion = [2]
# for num in oddNums:
#     if rf.isPrime(num):
#         primesBelowMillion.append(num)

primesBelowMillionTuple = rf.primesBelow(1_000_000)
primesBelowMillion = primesBelowMillionTuple[0]
primesMap = primesBelowMillionTuple[1]

def findAllRotations(number):
    numStr = str(number)
    rotations = [numStr]
    for i in range(len(numStr)-1):
        numStr = f'{numStr[1:]}{numStr[0]}'
        rotations.append(numStr)
    return [int(rotation) for rotation in rotations]

circularPrimes = set()
for prime in primesBelowMillion:
    if '5' in str(prime) and len(str(prime)) != 1:
         continue
    if prime in circularPrimes:
        continue
    rotations = findAllRotations(prime)
    if all(primesMap[rotation] for rotation in rotations):
        circularPrimes.update(rotation for rotation in rotations)

timeB = time.time()

print(len(circularPrimes), timeB - timeA)
print(circularPrimes)

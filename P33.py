nums = list(range(11, 100))
digCxFracs = []
import math

for numerator in nums:
    if str(numerator)[1] == '0':
        continue
    for denominator in nums:
        if str(denominator)[1] == '0' or (denominator == numerator or numerator / denominator >= 1):
            continue

        numerStrList = [digit for digit in str(numerator)]
        denomStrList = [digit for digit in str(denominator)]

        if numerStrList[0] in denomStrList:
            toCancel = numerStrList[0]
            numerStrList.remove(toCancel)
            denomStrList.remove(toCancel)

            newNumer = int("".join(numerStrList))
            newDenom = int("".join(denomStrList))

            if newNumer / newDenom == numerator / denominator:
                digCxFracs.append((numerator, denominator))

        numerStrList = [digit for digit in str(numerator)]
        denomStrList = [digit for digit in str(denominator)]

        if numerStrList[1] in denomStrList:
            toCancel = numerStrList[1]
            numerStrList.remove(toCancel)
            denomStrList.remove(toCancel)

            newNumer = int("".join(numerStrList))
            newDenom = int("".join(denomStrList))

            if newNumer / newDenom == numerator / denominator:
                digCxFracs.append((numerator, denominator))

print(digCxFracs)

numerators = []
denominators = []
for fraction in digCxFracs:
    numerators.append(fraction[0])
    denominators.append(fraction[1])

multipliedNum = math.prod(numerators)
multipliedDen = math.prod(denominators)

gcd = math.gcd(multipliedNum, multipliedDen)
result = f'{multipliedNum//gcd}/{multipliedDen//gcd}'
print(result)
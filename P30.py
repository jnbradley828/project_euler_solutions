##Find the sum of all numbers that can be written as the sum of fifth powers of their digits.
'''
Some theoretical math to help us:
As we add digits to a number, the number is multiplied by at least 10.
However, the returned value only increases by the new digit^5.

So eventually, adding the same digit will cause the returned value to shift
from being too small compared to the returned value, to too large compared to
the returned value.

Thus, find the number of digits such that if all of them are 9's, and the 9-centric
number is greater than the returned value (9^5 * num_digits), no number with more
than this number of digits can returna value <= the number itself.

For 5th powers, this caps us at 999999.
'''

#Step 1: define a function that tests if the sum of the 5th powers of the digits of a number is equal to the number.

def sumPowersDigEqual(num: int, power: int):
    numString = str(num)
    sum = 0
    for digit in numString:
        sum += int(digit)**power
    if num == sum:
        return True
    else:
        return False

#Step 2: try each number from 2 (because it is given to us that 1 does not count) to our cap of 999999.

magicNums = []
power = 5
for i in range(2, 1_000_000):
    if sumPowersDigEqual(i, power) is True:
        magicNums.append(i)

print(f'Magic Numbers: {magicNums}\nSum: {sum(magicNums)}')
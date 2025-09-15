import math


# Just used this section to find our max constraint. It is 9,999,999,
# because with 8 digits, even 99,999,999 (max value per digit) yields only 7 digits
# Thus, only a number with less than 8 digits can yield this 'curious' number.
# def nineFacGen():
#     for numDigits in range(1,100):
#         yield f'{numDigits}: {int(numDigits * math.factorial(9))}'
#
# b = nineFacGen()
# while True:
#     inputi = input()
#     if inputi == '':
#         print(next(b))

curiousNums = []
for i in range(3,10_000_000):
    digitList = [digit for digit in str(i)]
    factorials = [math.factorial(int(digit)) for digit in digitList]
    answer = sum(factorials)
    if i == answer:
        curiousNums.append(i)
        print(i)

print('sum of all curious numbers:', sum(curiousNums))
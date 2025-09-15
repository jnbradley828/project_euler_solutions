#Find the sum of the numbers on the diagonals in a 1001 x 1001 spiral formed in this way:
"""
21 22 23 24 25
20  7  8  9 10
19  6  1  2 11
18  5  4  3 12
17 16 15 14 13

Step 1: Find the numbers to add. Actually pretty simple... notice the pattern.
1st Num = 25, subtract 4 and get 21, subtract 4 = 17, subtract 4 = 13, subtract 4 = 9, subtract 2 = 7...
So we start with top right corner as first number, subtract (leng-1) 4 times, then (leng-3) 4 times, etc
"""

sideLeng = 1001

def SubtractAndRecordx4(num: int, subtractor: int):
    values = []
    thisNum = num
    for i in range(4):
        thisNum = thisNum - subtractor
        values.append(thisNum)
    return values

diagonalValues = [sideLeng**2]
thisNumber = sideLeng**2
thisSubtractor = sideLeng - 1
while thisNumber > 1:
    for value in SubtractAndRecordx4(thisNumber, thisSubtractor):
        diagonalValues.append(value)
    thisNumber = diagonalValues[-1]
    thisSubtractor = thisSubtractor - 2

#Step 2: add them together...
sumDiagonals = sum(diagonalValues)
print(sumDiagonals)
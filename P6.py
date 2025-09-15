#Find the difference between the sum of squares and the square of the sum of the first 100 natural numbers.

n = int(input('Enter a number: '))    #Find the sum of the squares
sumSq = 0
for i in range(1, n+1):
    sumSq = (i**2) + sumSq
print('Sum of squares:', sumSq)

sqSum = 0     #Find the square of the sum
for i in range(1, n+1):
    sqSum = i + sqSum
sqSum = sqSum**2
print('Square of sum:', sqSum)

print('Difference:', sqSum-sumSq)   #Subtract
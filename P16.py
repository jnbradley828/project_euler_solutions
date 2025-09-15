## find the sum of the digits of the number 2^1000

exp = int(input('Enter a number: '))
x = str(2**exp)

sum = 0
for i in x:
    sum += int(i)
print(sum)
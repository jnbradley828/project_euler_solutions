#Find the sum of all even-valued numbers in the Fibonacci sequence whose values do not exceed 4 million.

fib = [1,2]

while fib[-1] <= 4000000:
    x = int(fib[-1]) + int(fib[-2])
    fib.append(x)

if fib[-1] >= 4000000:
    fib.remove(fib[-1])

sum = 0
for num in fib:
    if (num/2).is_integer() is True:
        sum = sum + num

print(sum)
#Find the sum of all multiples of 3 or 5 below number x. Use x=1000 to check.

# Optimized solution:

numsToAdd = set()

i = 3
n = 5

while i < 1000:
    numsToAdd.add(i)
    i += 3

while n < 1000:
    numsToAdd.add(n)
    n += 5

print(numsToAdd)
print(sum(numsToAdd))

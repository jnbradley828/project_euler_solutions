## What starting number less than 1 million produces the longest chain in the Collatz problem before returning to 1.

#function to check if a number is even
def is_even(x):
    if x % 2 == 0:
        return True
    else:
        return False

## loop to check each integer up to 1 million and record the longest chain.
maxChain = 0
maxInt = 0
for int in range(2,1000000):
    if int % 100 == 0: #to check progress and make sure this code isn't snail-like.
        print(int)
    i = int
    chain = 1
    while i > 1:
        if is_even(i) is True:
            i = i/2
            chain += 1
        elif is_even(i) is False:
            i = 3*i + 1
            chain += 1
    chain += 1
    if chain >= maxChain:
        maxChain = chain
        maxInt = int

print(maxInt, maxChain)

#Find the sum of all positive integers that cannot be written as the sum of two abundant numbers.
#Warning, this solution takes a while.

#Step 1: Define a function that finds sum of proper divisors of a number. (Borrow from P21)
def FindSumOfProperDivs(n: int):
    perf_divs = []
    for i in range(1, int(n / 2) + 1):
        if n % i == 0:
            perf_divs.append(i)

    result = sum(perf_divs)
    return result

#Step 2: Define a function that determines whether a number is abundant.
def IsAbundant(n: int):
    if FindSumOfProperDivs(n) > n:
        return True
    else:
        return False

#Step 3: Define a function that determines if a number has a pair of abundant addends.
def HasAbundantAddends(n: int):
    for i in range(1, int(n/2) + 1):
        if IsAbundant(i) is True and IsAbundant(n-i) is True:
            return True
        else:
            continue
    return False

#Step 4: Find sum of all positive integers for which HasAbundantAppends returns false.
#Hint: maximum number to try is 28122.
Sum = 0
for i in range(1, 28123):
    if i % 1000 == 0:
        print(f'{i} / 28123')
    if HasAbundantAddends(i) is False:
        Sum += i
print(Sum)
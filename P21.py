# find sum of all amicable numbers below 10,000

def FindSumOfProperDivs(n: int):
    perf_divs = []
    for i in range(1, int(n/2 + 1)):
        if n % i == 0:
            perf_divs.append(i)
    
    result = sum(perf_divs)
    return result

sums = {}
for i in range(2, 10000):
    this_sum = FindSumOfProperDivs(i)
    sums[i] = this_sum

amicables = []
for key, value in sums.items():
    if value != key and value in sums and sums[value] == key and key not in amicables and value not in amicables:
        amicables.append(key)
        amicables.append(value)

print(sum(amicables))
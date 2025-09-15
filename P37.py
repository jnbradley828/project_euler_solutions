import RepeatFunctions as rf

a=rf.primesBelow(1_000_000)

def checkTrunc(num: int):
    numStr = str(num)
    if len(numStr) == 1 or not rf.isPrime(num):
        return False
    else:
        reps = len(numStr) - 1
        for rep in range(reps):
            numStr = numStr[1:]
            if  not rf.isPrime(int(numStr)):
                return False
        numStr = str(num)
        for rep in range(reps):
            numStr = numStr[:-1]
            if  not rf.isPrime(int(numStr)):
                return False
        return True

truncatablePrimes = []
for prime in a[0]:
    if len(truncatablePrimes) >= 100:
        break
    else:
        if checkTrunc(prime):
            truncatablePrimes.append(prime)

print(truncatablePrimes, sum(truncatablePrimes))

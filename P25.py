#Find the first term in the Fibonacci sequence to contain 1000 digits.

FibSeq = [1,1]
while len(str(FibSeq[-1])) < 1000:
    FibSeq.append(FibSeq[-2] + FibSeq[-1])

FibInd = FibSeq.index(FibSeq[-1]) + 1
print(FibInd)
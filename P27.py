#Find the product a*b, such that y = x^2 + ax + b produces the maximum number of prime values of y in a row, starting at x=0. |a| < 1000, |b| <= 1000

def isPrime(i: int):
    if i <= 1:
        return False
    result = True
    for num in range(2, i):
        if i % num == 0:
            result = False
            return result
    return result

def quadRetPrime(a: int, b: int, n: int):
    answer = ( (n**2) + (a*n) + b )
    if isPrime(answer) is True:
        return True
    else:
        return False

def lenQuadPrimeSeq(a,b):
    lenSequence = 0
    thisN = 0
    while True:
        if quadRetPrime(a,b, thisN) is True:
            lenSequence += 1
            thisN += 1
            continue
        else:
            break
    return lenSequence

aRange = range(-999, 1000)
bRange = [n for n in range(2,1001) if isPrime(n) is True]

lenSoFar = 0
aSoFar = None
bSoFar = None

for ai in aRange:
    for bi in bRange:
        lenThisSeq = lenQuadPrimeSeq(ai, bi)
        if lenThisSeq > lenSoFar:
            lenSoFar = lenThisSeq
            aSoFar = ai
            bSoFar = bi
            print('a:', aSoFar, 'b:', bSoFar)

print(f'Result:\nLength: {lenSoFar}\na: {aSoFar}\nb: {bSoFar}\nProduct: {aSoFar*bSoFar}')
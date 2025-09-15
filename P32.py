#Find sum of all 1-9 pandigital multiplicand, multiplier, product combos (ie. 39 x 186 = 7254)


#Step 1: Define a function that determines whether a combination of numbers is pandigital.
def isPandigital(num: int or str, pRange: list):
    numStr = str(num)
    pRangeList = list(pRange)
    alreadyUsed = []
    for digit in numStr:
        if digit not in alreadyUsed and int(digit) in pRangeList:
            alreadyUsed.append(digit)
        else:
            return False

    for digit in pRangeList:
        if str(digit) not in alreadyUsed:
            return False
    return True

#Step 2: Define a function that takes a pandigital sequence and returns any valid products.
def pandigitalMultiplication(num: int or str or list):
    if isinstance(num, int):
        numStr = str(num)
    elif isinstance(num, str):
        numStr = num
    elif isinstance(num, list):
        try:
            numStr = ''.join(num)
        except:
            numStr = ''.join([str(digit) for digit in num])

    if len(numStr) < 3:
        return 'Error: Needs longer number.'
    digits = [int(n) for n in numStr]
    if isPandigital(numStr, range(min(digits), max(digits)+1)) is False:
        return 'Error: Needs to be a pandigital sequence.'

    results = []
    multiplySignIndex = range(1, len(numStr)-1)
    for signPosition in multiplySignIndex:
        for equalsPosition in range(signPosition+1,len(numStr)):
            multiplicand = int(numStr[:signPosition])
            multiplier = int(numStr[signPosition:equalsPosition])
            targetProduct = int(numStr[equalsPosition:])
            if multiplicand * multiplier == targetProduct:
                results.append(targetProduct)
    if results == []:
        return None
    else:
        return results

#Step 3: Define a function to find all permutations of a number.

def permutations(num: int or str or list):
    if isinstance(num, int):
        numStr = str(num)
        numList = [int(n) for n in numStr]
    elif isinstance(num, str):
        numList = [n for n in num]
    elif isinstance(num, list):
        numList = num
    else:
        raise ValueError("Input must be an integer, string, or list.")

    if len(numList) == 0:
        return [[]]

    currentPermutation = []
    for i in range(len(numList)):
        thisDigit = numList[i]

        remList = numList[:i] + numList[i+1:]

        for p in permutations(remList):
            currentPermutation.append([thisDigit] + p)
    return currentPermutation

#Step 4: test each permutation of 1-9 with our pandigitial multiplication function.

targetProducts = []
for permutation in permutations(123456789):
    thisResult = pandigitalMultiplication(permutation)
    if thisResult is not None:
        for result in thisResult:
            if result not in targetProducts:
                targetProducts.append(result)

print(sum(targetProducts))
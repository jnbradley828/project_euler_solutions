palinOneDig=list(range(1,10))
palinOneDig0=list(range(0,10))
palinTwoDig0=['00', 11, 22, 33, 44, 55, 66, 77, 88, 99]

palins={}
palins[1] = palinOneDig

def splitInHalf(x: int):
    xStr = str(x)
    if len(xStr) % 2 != 0:
        firstHalf= xStr[:(len(xStr)//2)]
        secondHalf= xStr[((len(xStr)//2)+1):]
    else:
        firstHalf= xStr[:(len(xStr)//2)]
        secondHalf = xStr[(len(xStr)//2):]
    return (firstHalf, secondHalf)

numDig=2
while numDig < 7:
    thisSet =[]

    if numDig == 2:
        for palin in palins[1]:
            nextPalin = int(f'{palin}{palin}')
            thisSet.append(nextPalin)
        palins[numDig] = thisSet
        numDig += 1

    elif numDig % 2 != 0:
        lenToSplit = numDig-1
        for palin in palins[lenToSplit]:
            firstHalfP = splitInHalf(palin)[0]
            secondHalfP = splitInHalf(palin)[1]
            for oneDig in palinOneDig0:
                nextPalin = f'{firstHalfP}{oneDig}{secondHalfP}'
                thisSet.append(nextPalin)
        palins[numDig] = thisSet
        numDig += 1

    else:
        lenToSplit = numDig-2
        for palin in palins[lenToSplit]:
            firstHalfP = splitInHalf(palin)[0]
            secondHalfP = splitInHalf(palin)[1]
            for twoDig in palinTwoDig0:
                nextPalin = f'{firstHalfP}{twoDig}{secondHalfP}'
                thisSet.append(nextPalin)
        palins[numDig] = thisSet
        numDig += 1

# Now we have all our palindromes.
finalList = []

for list in list(palins.values()):
    for item in list:
        binNum = bin(int(item))
        binNumFxd = binNum.lstrip('-0b')
        binSplit = splitInHalf(binNumFxd)
        if binSplit[0] == binSplit[1][::-1]:
            finalList.append(int(item))

print(sum(finalList))

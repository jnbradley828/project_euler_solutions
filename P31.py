#  £1 = 100p
#  The available coins are: 1p, 2p, 5p, 10p, 20p, 50p, £1, and £2
#  How many ways can £2 be made using these coins?

#Step 1: Find all possible value combinations for each coin.

coinList = [1,2,5,10,20,50,100,200]
targetValue = 200

valueList = []
for coin in coinList:
    maxCoins = int(targetValue/coin)
    thisCoinValues = []
    for coinNum in range(maxCoins+1):
        thisCoinValues.append(coinNum*coin)
    valueList.append(thisCoinValues)

#Calculate number of combinations just to make sure the time requirement is reasonable.
numCombinations = 1
for sublist in valueList:
    numCombinations = numCombinations * len(sublist)

#Step 2: Starting at the bottom with 200, find sums methodically by line.

while len(valueList) > 1:
    sums = []
    for valueBottom in valueList[-1]:
        for valueTop in valueList[-2]:
            if valueBottom+valueTop <= 200:
                sums.append(valueBottom+valueTop)
    valueList[-2] = sums
    del valueList[-1]

sums = [n for n in sums if n == 200]
print(f'Number of coin combinations to reach {targetValue} pence: {len(sums)}')
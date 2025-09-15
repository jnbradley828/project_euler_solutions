numDict = {1: 'one', 2: 'two', 3: 'three', 4: 'four', 5: 'five', 6: 'six', 7: 'seven', 8: 'eight', 9: 'nine', 10: 'ten', 11: 'eleven', 12: 'twelve', 13: 'thirteen', 14: 'fourteen', 15: 'fifteen', 16: 'sixteen', 17: 'seventeen', 18: 'eighteen', 19: 'nineteen', 20: 'twenty', 30: 'thirty', 40: 'forty', 50: 'fifty', 60: 'sixty', 70: 'seventy', 80: 'eighty', 90: 'ninety', 100: 'hundred', 1000: 'thousand'}

def write_num(x):
    if x <= 99 and x in numDict:
        return numDict[x]
    elif x in numDict and x > 99:
        return f'one {numDict[x]}'
    elif len(str(x)) == 2 and x >= 20:
        tens = int(str(x)[0] + '0')
        ones = int(str(x)[1])
        return f'{numDict[tens]} {numDict[ones]}'
    elif len(str(x)) == 3:
        hundsPre = int(str(x)[0])
        if int(str(x)[1]) + int(str(x)[2]) == 0:
            return f'{numDict[hundsPre]} hundred'
        if int(str(x)[1] + str(x)[2]) in numDict:
            tens = int(str(x)[1] + str(x)[2])
            return f'{numDict[hundsPre]} hundred and {numDict[tens]}'
        elif int(str(x)[1] + str(x)[2]) > 20:
            tens = int(str(x)[1] + '0')
            ones = int(str(x)[2])
            return f'{numDict[hundsPre]} hundred and {numDict[tens]} {numDict[ones]}'

sum = 0
for i in range(1,1001):
    print(write_num(i))
    String = write_num(i).replace(' ', '')
    sum += len(String)
    print(len(String))
print(sum)
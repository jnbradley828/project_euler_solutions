import csv

with open('P22_names.txt') as csvfile:
    names = list(csv.reader(csvfile, delimiter = ','))
names = names[0]
names.sort()

LetterMap = {chr(65 + i): i + 1 for i in range(0,26)}
    
def FindAlVal(word: str):
    values =[]
    for letter in word:
        values.append(LetterMap[letter])
    value = sum(values)
    return value

SumScores= 0
for index, name in enumerate(names):
    AlphaValue = FindAlVal(name)
    AlphaPos = index + 1
    NameScore = AlphaPos * AlphaValue
    SumScores += NameScore
    
print(SumScores)

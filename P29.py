#How many *distinct* terms are there of a^b for 2 <= a <= 100 and 2 <= b <= 100?

aRange = bRange = range(2,101)

terms = []
for ai in aRange:
    for bi in bRange:
        if ai**bi not in terms:
            terms.append(ai**bi)

print(len(terms))
#Find the product of the pythagorean triplet a*b*c where a+b+c = 1000
#a<b<c, a^2 + b^2 = c^2

for int1 in range (1,333): #a can't be larger than 333 because a<b<c and a+b+c=1000.
    for int2 in range (int1+1,500): #same logic as above
        for int3 in range (int2+1,997): #largest possible such that a+b+c=1000 is 1+2+997=1000. Of course, this will not be the answer.
            if int1 + int2 + int3 == 1000 and int1 < int2 and int2 < int3 and int1**2 + int2**2 == int3**2:
                a = int1
                b = int2
                c = int3

print(a,b,c)
print(a*b*c)

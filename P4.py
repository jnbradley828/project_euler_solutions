## Find largest palindrome made from the product of two 3 digit numbers.

lar=0
for x in range(100,1000):
    for y in range(100,1000):
        z = x*y
        if str(z) == str(z)[::-1] and z > lar:
            lar = z
            print(lar)
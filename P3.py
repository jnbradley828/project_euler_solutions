#Find largest prime factor of 600851475143

n = int(input('Number: '))
i = 2

while i < n:
    if n % i == 0:
        n = n / i
    else:
        i = i + 1

print(n)
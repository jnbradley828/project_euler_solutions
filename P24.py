#Find all lexicographic permutations of [0,1,2,3,4,5,6,7,8,9].

import math

#Step 1: Find the first permutation
digits = '0123456789'
target_perm = 1000000

digits_list = []
for character in digits:
    digits_list.append(character)

perm_1 = sorted(digits_list)

#Step 2: Find each digit with math.
target_perm += -1 #adjust so that target_perm(1) is the first permutation.

digits = []
while target_perm > 0:
    #Calculate this digit
    num_digits = len(digits_list)
    num_perms = math.factorial(num_digits)
    bucket_size = num_perms / num_digits
    this_dig_index = (target_perm) // bucket_size
    this_dig = digits_list[int(this_dig_index)]

    #Change values to set up next value
    digits_list.remove(this_dig)
    target_perm += - (bucket_size * this_dig_index)

    digits.append(this_dig)
for item in digits_list:
    digits.append(item)

print(digits)
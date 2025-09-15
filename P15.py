## Find the number of paths, going only down or right along the lines of a 20x20 grid, from the top left corner to the bottom right corner.
## I wish I understood the math behind this... guess I gotta study combinatorics, binomial coefficient...

import math

def binom_co(n, k):
    y = math.factorial(n)/(math.factorial(k)*math.factorial(n-k))
    return y

grid_size = 20

numLattice = binom_co(2*grid_size, grid_size)
print(numLattice)
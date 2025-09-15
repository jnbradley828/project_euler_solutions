#Find the maximum total from top to bottom of the triangle by moving only to adjacent numbers.
# This is also challenge 18, but with more rows.

with open('P67_triangle.txt', 'r') as file:
    triangle = file.read()

triangle_spl = triangle.split('\n')
triangle_2spl = [x.split(' ') for x in triangle_spl][:-1]
pyramid = [[int(item) for item in list] for list in triangle_2spl]
pyramid_reversed = list(reversed(pyramid))
print(pyramid_reversed)

for i, line in enumerate(pyramid_reversed):
    if i == 0:
        continue

    for j, item in enumerate(line):
        path1 = pyramid_reversed[i-1][j] + item
        path2 = pyramid_reversed[i-1][j+1] + item

        if path1 >= path2:
            pyramid_reversed[i][j] = path1
        elif path1 < path2:
            pyramid_reversed[i][j] = path2

print(pyramid_reversed[-1][0])
a = [[1, 2, 3], [4, 5, 6], [10, 11, 12], [7, 8, 9]]

katta = a[0]

for i in a:
    if sum(i) > sum(katta):
        katta = i

print(katta)
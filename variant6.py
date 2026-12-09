from math import ceil, log2

print("1)", 300 // 20 - ceil(15 * 4 / 8))
print("2)", 50 * ceil(5 * 6 / 8))

for n in range(1, 10000):
    i = ceil(log2(n))
    if 125300 * ceil(119 * i / 8) > 23 * 1024 * 1024:
        print("3)", n)
        break

print("4)", 400 // 20 - ceil(20 * 5 / 8))

for length in range(1, 1000):
    if 3000 * ceil(length * 11 / 8) > 1.5 * 1024 * 1024:
        print("5)", length - 1)
        break

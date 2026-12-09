from math import ceil, log2


N = 12
i = ceil(log2(N))
password = ceil(15 * i / 8)
total = 300 // 20
print("1)", total - password)


N = 30 + 10
i = ceil(log2(N))
number = ceil(5 * i / 8)
print("2)", 50 * number)


for N in range(1, 10000):
    i = ceil(log2(N))
    number = ceil(119 * i / 8)
    if 125300 * number > 23 * 1024 * 1024:
        print("3)", N)
        break


N = 26
i = ceil(log2(N))
password = ceil(20 * i / 8)
total = 400 // 20
print("4)", total - password)


N = 10 + 52 + 964
i = ceil(log2(N))
for length in range(1, 1000):
    number = ceil(length * i / 8)
    if 3000 * number > 1.5 * 1024 * 1024:
        print("5)", length - 1)
        break

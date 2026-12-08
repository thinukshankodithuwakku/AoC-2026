seed = 'qkftmdcw'
start = 1485
length = 16
i = 0

while len(seed) < start + length:
    if i == 0:
        seed += seed[0]
    else:

        seed += seed[i:2*i + 1][::-1]

    i += 1

print(seed[start - 1: start - 1 + length])
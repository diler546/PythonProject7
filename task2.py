sequence = [1, 2, 2, 4, 5, 5, 2, 8, 9, 9, 8, 8, 8, 9, 9]

result = []

for i in range (len(sequence)):
    for j in range (i+1, len(sequence)):
        if sequence[i] == sequence[j]:
            if sequence[i] not in result:
                result.append(sequence[i])

print(result)

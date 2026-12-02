
with open("./input.txt", "r") as f:
    lines = [i.strip() for i in f.readlines()]

numbers = [int(i) for i in lines]
unique_ids = set(numbers)
id_count = {key:0 for key in unique_ids}

for i in numbers:
    id_count[i] += 1

sorted_ids = []

for k,v in id_count.items():
    for idx,i in enumerate(sorted_ids):
        if v >= id_count[i]:
            sorted_ids.insert(idx, k)
            break
    else:
        sorted_ids.append(k)

answer = 1
for i in range(3):
    answer *= sorted_ids.pop(0)

print(f"Part 1 answer:\n{answer}")


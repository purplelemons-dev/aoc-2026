
with open("./input.txt", "r") as f:
    lines = [i.strip() for i in f.readlines()]

trail = list("roygbv")
previous = "r"
current = 0

for i in lines[0]:
    if i == previous:
        current += 6
        continue

    for j in range(trail.index(i)):
        trail.append(trail.pop(0))
        current += 1

    previous = i

print(f"Day 2 Part 1: {current}")


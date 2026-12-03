
with open("./input.txt", "r") as f:
    lines = [i.strip() for i in f.readlines()]

trail = list("roygbv")
totals = {char: 0 for char in trail}
previous = "r"
current = 0

for i in lines[0]:
    totals[i] += 1

new_instructions = ""
remaining = list("oygbvr")[::-1] # the order was revealed to me in a dream

for char in remaining:
    new_instructions += char * totals[char]

for i in new_instructions:
    if i == previous:
        current += 6
        continue

    for j in range(trail.index(i)):
        trail.append(trail.pop(0))
        current += 1

    previous = i

print(f"Day 2 Part 2: {current}")


import sys

if len(sys.argv) != 2:
    print("Usage: solution.py <filename>")
    sys.exit(1)

file = sys.argv[1]

with open (file) as f:
    lines = f.readlines()[:-1] # assumes input ends in newline

ids = {}
for line in lines:
    line = line.strip("\n")
    key = int(line)
    if key not in ids.keys():
        ids[key] = 1
    else:
        ids[key] = ids[key] + 1
top_3 = sorted(ids.items(), key=lambda x: x[1], reverse=True)[:3]        
bottom_3 = sorted(ids.items(), key=lambda x: x[1])[:3]
part1 = top_3[0][0] * top_3[1][0] * top_3[2][0]
part2 = bottom_3[0][0] * bottom_3[1][0] * bottom_3[2][0]

print(f"Part 1: {part1}")
print(f"Part 2: {part2}")

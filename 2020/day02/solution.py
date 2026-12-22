import sys

if len(sys.argv) != 2:
    print("Usage: solution.py <filename>")
    sys.exit(1)

file = sys.argv[1]

with open (file) as f:
    lines = f.readlines()[:-1] # assumes input ends in newline

part1 = 0
part2 = 0
for line in lines:
    line = line.strip("\n")
    
    line = line.split()
    mintimes = int(line[0].split('-')[0])
    maxtimes = int(line[0].split('-')[1])
    char = line[1].replace(":","")
    password = line[2]

    occurances = password.count(char)
    if mintimes <= occurances and occurances <= maxtimes:
        part1 += 1
        #print("pass", line)

    if password[mintimes-1] == char and password[maxtimes-1] != char:
        part2 += 1
    if password[mintimes-1] != char and password[maxtimes-1] == char:
        part2 += 1

print(f"Part 1: {part1}")
print(f"Part 2: {part2}")


import sys

if len(sys.argv) != 2:
    print("Usage: solution.py <filename>")
    sys.exit(1)

file = sys.argv[1]

with open (file) as f:
    lines = f.readlines()[:-1] # assumes input ends in newline


pattern = {"r":0,
           "o":1,
           "y":2,
           "g":3,
           "b":4,
           "v":5}

def getKey(value):
    return next((k for k,v in pattern.items() if v == value), None)


def travel(line):
    dist = 0
    for color in line:
        #print(dist,getKey(dist % 6),end=" ->\n ")
        #print(color,pattern[color],end = ", ")
        if pattern[color] > pattern[getKey(dist % 6)]:
            dist += (pattern[color] - pattern[getKey(dist % 6)])
        #    print(">",color,dist % 6 - pattern[color], dist)
        elif pattern[color] == pattern[getKey(dist % 6)]:
            dist += 6
        #    print("=",color, 6, dist)
        else:
            dist += (6 + (pattern[color] - pattern[getKey(dist %6)]))
        #    print("<",color,dist % 6, dist)
    return dist

def rearrange(line):
    r = line.count("r")
    o = line.count("o")
    y = line.count("y")
    g = line.count("g")
    b = line.count("b")
    v = line.count("v")
    
    counts = {"r":r,
              "o":o,
              "y":y,
              "g":g,
              "b":b,
              "v":v}


    alphabet = "rvbgyo"
    #newline = "r" * counts["r"]
    newline = ""
    for color in alphabet:
        newline += (color * counts.get(color,0))
    #print(newline)
    


    return newline


for line in lines:
    line = line.strip("\n")
    #print (line)
    part1 = travel(line)
    newline = rearrange(line)
    part2 = travel(newline)

print(f"Part 1: {part1}")
print(f"Part 2: {part2}")

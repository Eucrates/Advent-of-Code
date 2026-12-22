import sys

if len(sys.argv) != 2:
    print("Usage: solution.py <filename>")
    sys.exit(1)

file = sys.argv[1]

with open (file) as f:
    lines = f.readlines()[:-1] # assumes input ends in newline


nums = []
for line in lines:
    line = line.strip("\n")
    nums.append(int(line))

part1 = None
part2 = None
for i in range(len(nums)-2):
    if part2:
        break
    for j in range(i+1,len(nums)-1):
        if part2: 
            break
        if nums[i] + nums[j] == 2020:
            part1 = nums[i] * nums[j]
        for k in range(j+1, len(nums)):
            if nums[i] + nums[j] + nums[k] == 2020:
                part2= nums[i] * nums[j] * nums[k]
                break


print(f"Part 1: {part1}")
print(f"Part 2: {part2}")


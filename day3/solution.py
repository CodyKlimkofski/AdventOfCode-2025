from joltage_finder import JoltageFinder

input = open('day3/input.txt', 'r').readlines()

joltage_finder = JoltageFinder()
part_1_total = 0
part_2_total = 0

for line in input:
    line = line.strip()
    part_1_total += joltage_finder.find_highest_joltage_part_1(line)
    part_2_total += joltage_finder.find_highest_joltage_part_2(line)

print("Part 1 Total:", part_1_total)
print("Part 2 Total:", part_2_total)
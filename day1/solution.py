from dialSolver import DialSolver

#same input for both days
input = open('day1/input.txt', 'r')
instructions = input.readlines()

solver = DialSolver(instructions)

print("Day 1 Solution:", solver.process_instructions_day1())
print("Day 2 Solution:", solver.process_instructions_day2())
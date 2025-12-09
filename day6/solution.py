from problem_solver import ProblemSolver

input = open('day6/input.txt').read()

solver = ProblemSolver()
problem_array = solver.parse(input)
day_1_solution = solver.solve_day_1(problem_array)
print(f'Part 1 solution: {day_1_solution}')

day_2_solution = solver.solve_day_2(problem_array)
print(f'Part 2 solution: {day_2_solution}')
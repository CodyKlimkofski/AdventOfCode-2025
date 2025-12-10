from beam_calculator import BeamCalculator

input = open('day7/input.txt').read().strip().split('\n')

calculator = BeamCalculator()

beam_map = calculator.calculate_beam_map(input)

part_1_solution = calculator.count_beam_splits(beam_map)
print(f'Part 1 solution: {part_1_solution}')

part_2_solution = calculator.count_timelines(input)
print(f'Part 2 solution: {part_2_solution}')
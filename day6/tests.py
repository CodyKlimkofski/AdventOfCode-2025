from problem_solver import ProblemSolver
import pytest 

@pytest.fixture
def solver():
    return ProblemSolver()

def test_parse_lines(solver):
    input_text = 'ab cd\nef gh'
    expected_output = [['ab', 'ef'], ['cd', 'gh']]
    assert solver.parse(input_text) == expected_output

def test_solve_day_1(solver):
    problem_array = [['2', '2', '+'], ['3', '3', '+'], ['4', '4', '+']]
    assert solver.solve_day_1(problem_array) == 18

def test_solve_day_2(solver):
    problem_array = [['123', ' 45', '  6', '*  '], ['328', ' 64', ' 98', '+  '], [' 51', '387', '215', '*  '], [' 64', ' 23', '314', '+  ']]
    assert solver.solve_day_2(problem_array) == 3264322

def test_get_numbers_from_column(solver):
    problem = [['12', '34'], ['56', '78'], ['+', '+']]
    expected_numbers = ['1256', '3478', '+']
    assert solver.get_numbers_and_operator_from_column(problem) == expected_numbers
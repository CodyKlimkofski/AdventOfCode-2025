import pytest
from dialSolver import DialSolver

@pytest.fixture(scope="module")
def input_lines():
    with open('day1/input.txt', 'r') as f:
        return f.readlines()

@pytest.fixture
def solver(input_lines):
    return DialSolver(input_lines)

def test_read_input_file(input_lines):
    assert len(input_lines) > 0

def test_dial_solver_initialization(solver, input_lines):
    assert solver.position == 50
    assert solver.number_of_zeroes == 0
    assert solver.instructions == input_lines

def test_rotational_value():
    solver = DialSolver([])
    assert solver.get_rotational_value('L10') == -10
    assert solver.get_rotational_value('R20') == 20

def test_rotate_dial():
    solver = DialSolver([])
    solver.rotate_dial(30)
    assert solver.position == 80
    solver.rotate_dial(-90)
    assert solver.position == 90
    solver.rotate_dial(15)
    assert solver.position == 5
    solver.rotate_dial(95)
    assert solver.position == 0
    solver.rotate_dial(-1001)
    assert solver.position == 99

def test_count_intermediary_zeroes():
    solver = DialSolver([])
    solver.position = 10
    assert solver.count_intermediary_zeroes(95) == 1
    assert solver.count_intermediary_zeroes(190) == 2
    solver.position = 90
    assert solver.count_intermediary_zeroes(-95) == 1
    assert solver.count_intermediary_zeroes(-190) == 2
    solver.position = 0
    assert solver.count_intermediary_zeroes(100) == 1
    assert solver.count_intermediary_zeroes(-100) == 1
    solver.position = 99
    assert solver.count_intermediary_zeroes(2) == 1
    assert solver.count_intermediary_zeroes(-2) == 0
import pytest
from beam_calculator import BeamCalculator

@pytest.fixture
def calculator():
    return BeamCalculator()

def test_calculate_splitting_with_no_splits(calculator):
    line_above = '.|.'
    line = '...'
    expected_line = '.|.'
    assert calculator.calculate_splitting(line, line_above) == expected_line

def test_calculate_splitting_with_splits(calculator):
    line_above = '..|..'
    line = '..^..'
    expected_line = '.|^|.'
    assert calculator.calculate_splitting(line, line_above) == expected_line

def test_calculate_beam_map(calculator):
    input_lines = [
        '..|..',
        '..^..',
        '.....'
    ]
    expected_beam_map = [
        '..|..',
        '.|^|.',
        '.|.|.'
    ]
    assert calculator.calculate_beam_map(input_lines) == expected_beam_map

def test_count_beam_splits(calculator):
    beam_map = [
        '..|..',
        '.|^|.',
        '.|.|.'
    ]
    assert calculator.count_beam_splits(beam_map) == 1

def test_count_timelines(calculator):
    input_lines = [
        '...S...',
        '.......',
        '...^...',
        '..^.^..',
        '.......'
    ]
    assert calculator.count_timelines(input_lines) == 4
    
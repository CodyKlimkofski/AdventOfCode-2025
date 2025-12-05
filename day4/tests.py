import pytest
from roll_counter import RollCounter

@pytest.fixture(scope='module')
def roll_counter():
    roll_lines = [
        "...@....",
        "..@@@...",
        ".@@@@@..",
        "...@....",
        "........",
    ]

    return RollCounter(roll_lines)

def test_count_valid_rolls(roll_counter):
    assert roll_counter.count_valid_rolls() == 4

def test_is_valid_roll(roll_counter):
    valid_roll = [
        "...",
        ".@.",
        "..."
    ]
    invalid_roll = [
        "@@@",
        "@@@",
        "@@@"
    ]

    assert roll_counter.is_valid_roll(valid_roll) == True
    assert roll_counter.is_valid_roll(invalid_roll) == False

    invalid_roll = [
        "@@@",
        "@@.",
        "..."
    ]

    assert roll_counter.is_valid_roll(invalid_roll) == False

def test_repeated_removal():
    """Test the repeated removal process from the challenge example"""
    roll_lines = [
        "..@@.@@@@.",
        "@@@.@.@.@@",
        "@@@@@.@.@@",
        "@.@@@@..@.",
        "@@.@@@@.@@",
        ".@@@@@@@.@",
        ".@.@.@.@@@",
        "@.@@@.@@@@",
        ".@@@@@@@@.",
        "@.@.@@@.@.",
    ]

    counter = RollCounter(roll_lines)

    while True:
        valid_rolls = counter.count_valid_rolls()
        if valid_rolls == 0:
            break
        counter.remove_valid_rolls(counter.rollAddresses)

    assert counter.removedRolls == 43

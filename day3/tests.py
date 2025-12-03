import pytest

@pytest.fixture(scope="module")
def joltage_finder():
    from joltage_finder import JoltageFinder
    return JoltageFinder()

def test_find_highest_joltage_part_1(joltage_finder):
    assert joltage_finder.find_highest_joltage_part_1('1234567891') == 91
    assert joltage_finder.find_highest_joltage_part_1('9876543210') == 98
    assert joltage_finder.find_highest_joltage_part_1('1111111111') == 11
    assert joltage_finder.find_highest_joltage_part_1('0000000000') == 0
    assert joltage_finder.find_highest_joltage_part_1('1357924680') == 98

def test_find_highest_joltage_part_2(joltage_finder):
    assert joltage_finder.find_highest_joltage_part_2('000000000000999999999999') == 999999999999
    assert joltage_finder.find_highest_joltage_part_2('101010101010101010101010') == 111111111111
    assert joltage_finder.find_highest_joltage_part_2('123456789012345678909876') == 945678909876
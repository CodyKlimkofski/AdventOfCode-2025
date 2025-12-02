import pytest

from id_validator import idValidator

@pytest.fixture(scope="module")
def input_text():
    with open('day2/test-input.txt', 'r') as f:
        return f.read()

@pytest.fixture
def validator(input_text):
    return idValidator(input_text)

def test_read_input_file(input_text):
    assert len(input_text) > 0

def test_id_validator_initialization(validator, input_text):
    assert validator.id_ranges == input_text.strip().split(',')
    assert validator.invalidIdSumPart1 == 0

def test_is_invalid_part_1(validator):
    assert validator.is_invalid_part_1('122')    == False
    assert validator.is_invalid_part_1('1212')   == True 
    assert validator.is_invalid_part_1('123123') == True
    assert validator.is_invalid_part_1('012')    == True
    assert validator.is_invalid_part_1('123')    == False 
    assert validator.is_invalid_part_1('1')      == False


def test_is_invalid_part_2(validator):
    assert validator.is_invalid_part_2('1234')   == False
    assert validator.is_invalid_part_2('1212')   == True
    assert validator.is_invalid_part_2('121212') == True 
    assert validator.is_invalid_part_2('0123')   == True
    assert validator.is_invalid_part_2('1111')   == True 
    assert validator.is_invalid_part_2('9')      == False

def test_get_invalid_id_sum(validator):
    assert validator.get_invalid_id_sum()[0] == 3164
    assert validator.get_invalid_id_sum()[1] == 248752
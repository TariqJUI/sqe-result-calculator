import pytest
from calculator import calculate_grade


def test_valid_marks():
    assert calculate_grade(85) == "A"
    assert calculate_grade(65) == "B"
    assert calculate_grade(55) == "C"
    assert calculate_grade(40) == "Fail"


def test_boundary_values():
    assert calculate_grade(0) == "Fail"
    assert calculate_grade(100) == "A"


def test_invalid_values():
    with pytest.raises(ValueError):
        calculate_grade(-5)
    with pytest.raises(ValueError):
        calculate_grade(105)
